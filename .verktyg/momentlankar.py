"""Kontrollerar att momentnamn länkar till momentet enligt `Momentlänkar` i
CONTRIBUTING.md.

Användning från repots rot:

    python .verktyg/momentlankar.py

Kontrollen hittar bara momentens exakta namn, det vill säga rubriken i
momentets `README.md`, när de står utan länk i kursmaterialets prosa. Namn med
ett enda ord, som ”Arrayer” och ”SvelteKit”, är också vanliga ord och
kontrolleras inte. Det egna momentets namn, rubriker, kod och omnämnanden i
`UNDANTAG` godkänns. Övriga omnämnanden, till exempel ”moment 3”, kontrolleras
av den som skriver.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path, PurePosixPath

from gemensamt import MOMENTKATALOG, ROOT, RUBRIK, Dokument, kurs, rapportera, sparade_filer

# Text där ett momentnamn inte avser momentet, till exempel ett begrepp i en
# begreppslista. Nyckeln är filen och värdet texten utan Markdown.
UNDANTAG: dict[str, tuple[str, ...]] = {
    "programmering-1/01-introduktion/begrepp.md": ("Grafiskt användargränssnitt (GUI)",),
    "webbutveckling-1/01-introduktion/terminologi-och-begrepp.md": ("Responsiv webbdesign, flytande",),
    "webbserverprogrammering-1/nodejs/00-introduktion/projektmallen.md": (
        "konfigurera Node.js, Express och MariaDB för hand",
    ),
}


def olankad_text(rad: str) -> str:
    """Radens prosa utan kodspann, länkar, bilder, HTML-taggar och betoning."""
    text = re.sub(r"(`+).*?\1", " ", rad)
    text = re.sub(r"!?\[(?:[^\[\]]|\[[^\]]*\])*\]\([^)]*\)", " ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\*+", "", text)


def momentnamn(rot: Path, filer: list[str]) -> dict[str, set[str]]:
    """Momentnamn med flera ord och katalogerna för momenten med namnet."""
    namn: dict[str, set[str]] = {}
    for sokvag in filer:
        katalog = PurePosixPath(sokvag).parent
        if katalog.name and MOMENTKATALOG.match(katalog.name) and sokvag.endswith("/README.md"):
            rubrik = next((r.text for r in Dokument.las(sokvag, rot).rubriker if r.niva == 1), "")
            if len(rubrik.split()) > 1:
                namn.setdefault(rubrik, set()).add(f"{katalog}/")
    return namn


def ar_kursmaterial(sokvag: str) -> bool:
    delar = PurePosixPath(sokvag).parts
    return (
        sokvag.endswith(".md")
        and kurs(sokvag) is not None
        and not delar[1].startswith(".")
        and "node_modules" not in delar
    )


def kontrollera_dokument(rot: Path, sokvag: str, namn: dict[str, set[str]]) -> list[str]:
    monster = {
        n: re.compile(rf"(?<![\w-]){re.escape(n)}(?![\w-]|\.\d)")
        for n, kataloger in namn.items()
        if not any(sokvag.startswith(k) for k in kataloger)
    }
    fynd = []
    for nr, rad in Dokument.las(sokvag, rot).prosarader:
        if RUBRIK.match(rad):
            continue
        text = olankad_text(rad)
        for fras in UNDANTAG.get(sokvag, ()):
            text = text.replace(fras, " ")
        fynd.extend(
            f"{sokvag}:{nr}: momentnamnet ”{n}” ska länka till momentet"
            for n, m in monster.items()
            if m.search(text)
        )
    return fynd


def kontrollera(rot: Path = ROOT) -> list[str]:
    filer = sparade_filer(rot)
    namn = momentnamn(rot, filer)
    fynd = []
    for sokvag in filer:
        if ar_kursmaterial(sokvag):
            fynd.extend(kontrollera_dokument(rot, sokvag, namn))
    return fynd


def main() -> int:
    return rapportera(kontrollera())


if __name__ == "__main__":
    sys.exit(main())
