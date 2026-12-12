"""Kontrollerar kurs- och momentöversikterna enligt `Katalogstruktur` och
`Nytt dokument` i CONTRIBUTING.md.

Användning från repots rot:

    python .verktyg/oversikter.py

Varje kurs, spår, momentkatalog och grupp i `extra/` ska ha en `README.md`
utan metadatablock. Metadataraden under huvudrubriken följer mönstret

- kurs: `_<kurs> · Planering_`
- spår: `_<kurs> · <spår>_`
- moment: `_<kurs> · [<spår> · ]Moment <n> · <moment>_`
- grupp i `extra/`: `_Extra · <grupp>_`

där namnen är huvudrubrikerna i respektive `README.md`. Innehåller översikten
bearbetat material, till exempel en planering, får raden avslutas med
` · <författare>` enligt `Metadata`. Momentöversikten och
gruppöversikten ska under `Innehåll` länka till varje kursdokument i katalogen.
Spårets översikt ska länka till varje moment i spåret.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

from gemensamt import (
    MOMENTKATALOG,
    ROOT,
    Dokument,
    ar_kurs,
    ar_kursdokument,
    lankar,
    normalisera,
    rapportera,
    sparade_filer,
    sparade_kataloger,
)

INNEHALL = "Innehåll"
PERSON = r"(?:\[[^\]·]+\]\(https://github\.com/[A-Za-z0-9-]+\)|[^\[\]()·_,]+)"
PERSONER = rf"{PERSON}(?: och {PERSON})*"
FORFATTARE = re.compile(rf" · {PERSONER}(?:, reviderad av {PERSONER})?_")


def oversiktskataloger(kataloger: set[str]) -> list[str]:
    """Kurser, spår, grupper i `extra/` och momentkataloger."""
    resultat = []
    for katalog in sorted(kataloger):
        delar = PurePosixPath(katalog).parts
        if not delar or not ar_kurs(delar[0]) or "kod" in delar:
            continue
        if any(d.startswith(".") for d in delar):
            continue
        if len(delar) == 1:
            resultat.append(katalog)
        elif delar[0] == "extra" and len(delar) == 2:
            resultat.append(katalog)
        elif delar[0] != "extra" and MOMENTKATALOG.match(delar[-1]):
            resultat.append(katalog)
        elif delar[0] != "extra" and len(delar) == 2 and any(
            PurePosixPath(k).parent.as_posix() == katalog and MOMENTKATALOG.match(PurePosixPath(k).name)
            for k in kataloger
        ):
            resultat.append(katalog)
    return resultat


def huvudrubrik(dok: Dokument) -> str | None:
    return next((r.text for r in dok.rubriker if r.niva == 1), None)


def metadatarad(dok: Dokument) -> tuple[int, str] | None:
    """Första icketomma raden efter huvudrubriken."""
    rubrik = next((r for r in dok.rubriker if r.niva == 1), None)
    if rubrik is None:
        return None
    for i in range(rubrik.rad, len(dok.rader)):
        if dok.rader[i].strip():
            return i + 1, dok.rader[i]
    return None


def forvantad_rad(katalog: str, namn: dict[str, str]) -> str | None:
    """Metadataraden som översikten i katalogen ska ha, eller None om den inte kontrolleras."""
    delar = PurePosixPath(katalog).parts
    if delar[0] == "extra":
        return f"_Extra · {namn[katalog]}_" if len(delar) == 2 else None
    kurs = namn.get(delar[0])
    if kurs is None:
        return None
    if len(delar) == 1:
        return f"_{kurs} · Planering_"
    if not MOMENTKATALOG.match(delar[-1]):
        return f"_{kurs} · {namn[katalog]}_"
    led = [kurs]
    if len(delar) == 3:
        spar = namn.get("/".join(delar[:2]))
        if spar is None:
            return None
        led.append(spar)
    led += [f"Moment {int(delar[-1][:2])}", namn[katalog]]
    return "_" + " · ".join(led) + "_"


def rad_stammer(rad: str, forvantad: str) -> bool:
    """Raden är den förväntade, eventuellt följd av översiktens författare."""
    stam = forvantad[:-1]
    return rad == forvantad or (rad.startswith(stam) and FORFATTARE.fullmatch(rad[len(stam):]) is not None)


def innehallslankar(dok: Dokument) -> set[str | None]:
    """Sökvägar relativt katalogen som avsnittet `Innehåll` länkar till."""
    start = next((r for r in dok.rubriker if r.niva == 2 and r.text == INNEHALL), None)
    if start is None:
        return set()
    slut = next((r.rad for r in dok.rubriker if r.rad > start.rad and r.niva <= 2), None)
    resultat = set()
    for nr, rad in dok.prosarader:
        if nr <= start.rad or (slut is not None and nr >= slut):
            continue
        for lank in lankar(rad):
            delar = urlsplit(lank.mal)
            if not delar.scheme and delar.path:
                resultat.add(normalisera(unquote(delar.path)))
    return resultat


def kontrollera(rot: Path = ROOT) -> list[str]:
    filer = sparade_filer(rot)
    filmangd = set(filer)
    fynd = []
    kataloger = oversiktskataloger(sparade_kataloger(filer))
    oversikter: dict[str, Dokument] = {}
    namn: dict[str, str] = {}
    for katalog in kataloger:
        readme = f"{katalog}/README.md"
        if readme in filmangd:
            oversikter[katalog] = Dokument.las(readme, rot)
            rubrik = huvudrubrik(oversikter[katalog])
            if rubrik:
                namn[katalog] = rubrik
    for katalog in kataloger:
        readme = f"{katalog}/README.md"
        if katalog not in oversikter:
            fynd.append(f"{katalog}/: README.md saknas")
            continue
        dok = oversikter[katalog]
        if dok.har_frontmatter:
            fynd.append(f"{readme}:1: översikter skrivs utan metadatablock")
        if katalog not in namn:
            fynd.append(f"{readme}:1: huvudrubrik saknas")
            continue
        forvantad = forvantad_rad(katalog, namn)
        rad = metadatarad(dok)
        if forvantad is not None and (rad is None or not rad_stammer(rad[1], forvantad)):
            fynd.append(f"{readme}:{rad[0] if rad else 1}: metadataraden ska vara {forvantad}")
        if not MOMENTKATALOG.match(PurePosixPath(katalog).name) and not katalog.startswith("extra/"):
            if "/" in katalog:
                mal = {
                    normalisera(f"{katalog}/{unquote(urlsplit(lank.mal).path)}")
                    for _, text in dok.prosarader
                    for lank in lankar(text)
                }
                for moment in kataloger:
                    if moment.startswith(f"{katalog}/") and f"{moment}/README.md" not in mal:
                        fynd.append(f"{readme}: spårets översikt länkar inte till {moment}/README.md")
            continue
        listade = innehallslankar(dok)
        if not any(r.niva == 2 and r.text == INNEHALL for r in dok.rubriker):
            fynd.append(f"{readme}:1: avsnittet {INNEHALL} saknas")
            continue
        for fil in filer:
            if PurePosixPath(fil).parent.as_posix() == katalog and ar_kursdokument(fil):
                if PurePosixPath(fil).name not in listade:
                    fynd.append(f"{readme}: {INNEHALL} länkar inte till {PurePosixPath(fil).name}")
    return fynd


def main() -> int:
    return rapportera(kontrollera())


if __name__ == "__main__":
    sys.exit(main())
