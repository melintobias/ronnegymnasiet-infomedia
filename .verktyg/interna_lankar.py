"""Kontrollerar länkar till filer i repositoriet enligt `Konventioner` i CONTRIBUTING.md.

Användning från repots rot:

    python .verktyg/interna_lankar.py

Varje relativ länk och bild ska peka på en fil eller katalog som Git spårar,
och varje ankare i en länk till ett Markdown-dokument ska motsvara en rubrik
eller ett uttryckligt `id`. Länkar till repositoriet på GitHub ska vara
relativa. Mallarna i `.docs/mallar/` innehåller platshållare och kontrolleras
inte.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

from gemensamt import (
    ROOT,
    Dokument,
    lankar,
    normalisera,
    rapportera,
    sparade_filer,
    sparade_kataloger,
)

UNDANTAG = ("node_modules/", ".docs/mallar/")
REPO_URL = re.compile(
    r"^https?://github\.com/melintobias/ronnegymnasiet-infomedia/(?:blob|tree)/main/", re.I
)


def kontrollera(rot: Path = ROOT) -> list[str]:
    filer = sparade_filer(rot)
    kataloger = sparade_kataloger(filer)
    filmangd = set(filer)
    dokument: dict[str, Dokument] = {}

    def hamta(sokvag: str) -> Dokument:
        if sokvag not in dokument:
            dokument[sokvag] = Dokument.las(sokvag, rot)
        return dokument[sokvag]

    fynd = []
    for sokvag in filer:
        if not sokvag.endswith(".md") or sokvag.startswith(UNDANTAG) or "/node_modules/" in sokvag:
            continue
        dok = hamta(sokvag)
        for nr, rad in dok.prosarader:
            for lank in lankar(rad):
                plats = f"{sokvag}:{nr}"
                if REPO_URL.match(lank.mal):
                    fynd.append(f"{plats}: använd en relativ länk i stället för {lank.mal}")
                    continue
                delar = urlsplit(lank.mal)
                if delar.scheme or delar.netloc or lank.mal.startswith("//"):
                    continue
                if delar.path.startswith("/"):
                    fynd.append(f"{plats}: använd en relativ länk i stället för {lank.mal}")
                    continue
                if delar.path:
                    bas = str(PurePosixPath(sokvag).parent)
                    mal = normalisera(f"{bas}/{unquote(delar.path)}")
                    if mal is None or (mal not in filmangd and mal not in kataloger):
                        fynd.append(f"{plats}: länken leder till en saknad fil: {lank.mal}")
                        continue
                else:
                    mal = sokvag
                if delar.fragment and mal.endswith(".md") and mal in filmangd:
                    ankare = unquote(delar.fragment)
                    if ankare not in hamta(mal).ankare:
                        fynd.append(f"{plats}: ankaret saknas i {mal}: #{ankare}")
    return fynd


def main() -> int:
    return rapportera(kontrollera())


if __name__ == "__main__":
    sys.exit(main())
