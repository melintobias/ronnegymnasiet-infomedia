"""Kontrollerar att omnämnanden av moment länkar till momentet enligt
`Momentlänkar` i CONTRIBUTING.md.

Användning från repots rot:

    python .verktyg/momentlankar.py

Kontrollen hittar numrerade omnämnanden som ”moment 3” och ”moment 3, 5 och
6” i kursmaterialets prosa. Varje nummer ska stå i en länktext. Ett moment
länkar inte till sig självt, så det egna momentets nummer godkänns utan länk,
utom när en annan kurs anges som i ”moment 6 i Programmering 1”. Kodblock,
kodspann, metadatablock, bildtexter och rubriker kontrolleras inte. Inte
heller planeringstabeller i översikterna, intervall som ”moment 1–6” eller
omnämnanden i `UNDANTAG`.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path, PurePosixPath

from gemensamt import (
    MOMENTKATALOG,
    ROOT,
    RUBRIK,
    Dokument,
    hitta_slut,
    kurs,
    rapportera,
    sparade_filer,
)

# Ett nummer eller flera i följd, som i ”moment 3, 5 och 6”.
OMNAMNANDE = re.compile(
    r"(?<![^\W_])[Mm]oment[ \t]+(\d+(?:[ \t]*(?:,|och|eller|[–-])[ \t]*\d+)*)(?![\w–-])"
)
NUMMER = re.compile(r"\d+")
ANNAN_KURS = re.compile(r"^[ \t]+i[ \t]+(Programmering|Webbutveckling|Webbserverprogrammering)[ \t]+(\d+)")

# Omnämnanden som inte avser ett moment i dagens kursmaterial, till exempel en
# tidigare numrering eller ett projektnamn. Nyckeln är filen och värdet den
# synliga text som omnämnandet står i.
UNDANTAG: dict[str, tuple[str, ...]] = {
    "programmering-1/README.md": ("var ett eget moment 2",),
    "programmering-1/01-introduktion/introduktion-till-programmering.md": ("här Moment 1",),
    "programmering-2/10-kommunikation-over-internet/README.md": ("var moment 7 i kursen",),
    # Nämner momentet i båda spåren och länkar sedan till dem var för sig.
    "extra/api-med-express/api-med-express.md": ("moment 6 i Webbserverprogrammering 1,",),
    "extra/api-med-flask/api-med-flask.md": ("moment 6 i Webbserverprogrammering 1,",),
    "webbserverprogrammering-1/nodejs/README.md": ("moment 5, Databashantering med PHP",),
    "webbutveckling-2/05-sveltekit-api/README.md": ("moment 7 i PHP-spåret",),
}


def synlig_text(rad: str, i_lank: bool = False) -> tuple[str, list[bool]]:
    """Radens synliga prosa och, för varje tecken, om det står i en länktext.
    Kodspann, bilder och HTML-taggar blir mellanslag."""
    text: list[str] = []
    mask: list[bool] = []

    def lagg_till(delar: str, lank: bool = i_lank) -> None:
        text.append(delar)
        mask.extend([lank] * len(delar))

    i = 0
    while i < len(rad):
        tecken = rad[i]
        if tecken == "\\":
            lagg_till(rad[i + 1 : i + 2])
            i += 2
            continue
        if tecken == "`":
            n = len(rad[i:]) - len(rad[i:].lstrip("`"))
            slut = rad.find("`" * n, i + n)
            lagg_till(" ")
            i = len(rad) if slut == -1 else slut + n
            continue
        if tecken in "![" and not rad.startswith("[^", i):
            bild = tecken == "!"
            start = i + 1 if bild else i
            if not bild or rad.startswith("[", start):
                text_slut = hitta_slut(rad, start, "[", "]")
                if text_slut != -1 and rad[text_slut + 1 : text_slut + 2] in ("(", "["):
                    oppna, stang = ("(", ")") if rad[text_slut + 1] == "(" else ("[", "]")
                    mal_slut = hitta_slut(rad, text_slut + 1, oppna, stang)
                    if mal_slut != -1:
                        if bild:
                            lagg_till(" ")
                        else:
                            inre, inre_mask = synlig_text(rad[start + 1 : text_slut], True)
                            text.append(inre)
                            mask.extend(inre_mask)
                        i = mal_slut + 1
                        continue
        if tecken == "<":
            m = re.match(r"<[^<>]+>", rad[i:])
            if m:
                lagg_till(" ")
                i += m.end()
                continue
        if tecken == "*":
            i += 1
            continue
        lagg_till(tecken)
        i += 1
    return "".join(text), mask


def eget_moment(sokvag: str) -> tuple[str, int] | None:
    """Kursen och numret för momentet som filen ligger i, eller None."""
    delar = PurePosixPath(sokvag).parts[:-1]
    for katalog in reversed(delar):
        if MOMENTKATALOG.match(katalog):
            return delar[0], int(katalog[:2])
    return None


def ar_kursmaterial(sokvag: str) -> bool:
    delar = PurePosixPath(sokvag).parts
    return (
        sokvag.endswith(".md")
        and kurs(sokvag) is not None
        and not delar[1].startswith(".")
        and "node_modules" not in delar
    )


def kontrollera_dokument(rot: Path, sokvag: str) -> list[str]:
    dok = Dokument.las(sokvag, rot)
    eget = eget_moment(sokvag)
    fynd = []
    i_tabell = i_planering = False
    for nr, rad in dok.prosarader:
        tabellrad = rad.lstrip().startswith("|")
        if tabellrad and not i_tabell:
            # Rubrikraden avgör om tabellen är en planering med kolumnen Vecka.
            i_planering = PurePosixPath(sokvag).name == "README.md" and re.search(
                r"\|\s*Vecka\s*\|", rad
            ) is not None
        i_tabell = tabellrad
        if RUBRIK.match(rad) or (tabellrad and i_planering):
            continue
        text, mask = synlig_text(rad)
        undantagna = [
            range(m.start(), m.end())
            for fras in UNDANTAG.get(sokvag, ())
            for m in re.finditer(re.escape(fras), text)
        ]
        for m in OMNAMNANDE.finditer(text):
            if re.search(r"[–-]", m.group(1)):
                continue  # Intervall avgörs inte av regeln än.
            annan = ANNAN_KURS.match(text[m.end() :])
            mal_kurs = f"{annan.group(1).lower()}-{annan.group(2)}" if annan else kurs(sokvag)
            for n in NUMMER.finditer(m.group(1)):
                pos = m.start(1) + n.start()
                if mask[pos] or any(pos in r for r in undantagna):
                    continue
                if eget == (mal_kurs, int(n.group())):
                    continue
                fynd.append(
                    f"{sokvag}:{nr}: moment {n.group()} ska länka till momentet ({m.group().strip()})"
                )
    return fynd


def kontrollera(rot: Path = ROOT) -> list[str]:
    fynd = []
    for sokvag in sparade_filer(rot):
        if ar_kursmaterial(sokvag):
            fynd.extend(kontrollera_dokument(rot, sokvag))
    return fynd


def main() -> int:
    return rapportera(kontrollera())


if __name__ == "__main__":
    sys.exit(main())
