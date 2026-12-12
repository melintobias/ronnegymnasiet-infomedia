"""Kontrollerar katalognamn och bildernas placering enligt `Katalogstruktur`,
`Konventioner` och `Nytt dokument` i CONTRIBUTING.md.

Användning från repots rot:

    python .verktyg/namn.py

Katalognamn i kurserna skrivs med gemener och bindestreck utan Å, Ä och Ö.
En kurs innehåller momentkataloger med tvåsiffrigt nummerprefix, eventuellt
uppdelade i spår, och bildkatalogen `.img/`. Ett momentnummer
används bara en gång i kursen, eller i spåret. Bildkatalogen har en katalog
per moment (eller grupp i `extra/`), plus `planering`. Ett dokument visar
bara bilder från sitt moments bildkatalog. Innehållet i `kod/` kontrolleras
inte.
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
    kurs,
    kurskataloger,
    lankar,
    momentkatalog,
    normalisera,
    rapportera,
    sparade_filer,
    sparade_kataloger,
)

KATALOGNAMN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
KURSNAMN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*-\d+$")
BILDKATALOG = ".img"
PLANERING = "planering"


def i_kod(delar: tuple[str, ...]) -> bool:
    return "kod" in delar[:-1]


def kontrollera(rot: Path = ROOT) -> list[str]:
    filer = sparade_filer(rot)
    kataloger = sparade_kataloger(filer)
    fynd = []
    moment: dict[str, set[str]] = {k: set() for k in kurskataloger(filer)}
    for katalog in moment:
        if katalog != "extra" and not KURSNAMN.match(katalog):
            fynd.append(f"{katalog}/: kurskatalogen ska heta <kurs>-<nivå>, till exempel webbutveckling-1")

    nummer: dict[tuple[str, str], list[str]] = {}
    for katalog in sorted(kataloger):
        delar = PurePosixPath(katalog).parts
        if not delar or not ar_kurs(delar[0]) or i_kod(delar):
            continue
        namn = delar[-1]
        if BILDKATALOG in delar[:-1] and len(delar) > 3:
            continue
        if namn != BILDKATALOG and not KATALOGNAMN.match(namn):
            fynd.append(f"{katalog}/: katalognamnet ska skrivas med gemener och bindestreck utan Å, Ä och Ö")
        if delar[0] == "extra":
            if len(delar) == 2 and namn != BILDKATALOG:
                moment["extra"].add(namn)
            continue
        if MOMENTKATALOG.match(namn) and BILDKATALOG not in delar:
            moment[delar[0]].add(namn)
            nummer.setdefault(("/".join(delar[:-1]), namn[:2]), []).append(namn)
        if len(delar) == 2 and namn not in {BILDKATALOG} and not MOMENTKATALOG.match(namn):
            # Ett spår innehåller bara momentkataloger.
            barn = [
                k for k in kataloger
                if PurePosixPath(k).parent.as_posix() == katalog
            ]
            if not barn:
                fynd.append(f"{katalog}/: katalogen saknar nummerprefix och är inget spår med moment")
            for k in sorted(barn):
                if not MOMENTKATALOG.match(PurePosixPath(k).name):
                    fynd.append(f"{k}/: momentkataloger i ett spår ska ha tvåsiffrigt nummerprefix")

    for (overordnad, nr), namnen in nummer.items():
        if len(namnen) > 1:
            fynd.append(f"{overordnad}/: momentnumret {nr} används flera gånger: {', '.join(namnen)}")

    for katalog in sorted(kataloger):
        delar = PurePosixPath(katalog).parts
        if len(delar) == 3 and ar_kurs(delar[0]) and delar[1] == BILDKATALOG:
            if delar[2] != PLANERING and delar[2] not in moment[delar[0]]:
                fynd.append(f"{katalog}/: bildkatalogen motsvarar inget moment i {delar[0]}")

    for sokvag in filer:
        delar = PurePosixPath(sokvag).parts
        if not sokvag.endswith(".md") or not kurs(sokvag) or "kod" in delar:
            continue
        mom = momentkatalog(sokvag)
        forvantad = f"{delar[0]}/{BILDKATALOG}/{mom or PLANERING}/"
        dok = Dokument.las(sokvag, rot)
        for nr, rad in dok.prosarader:
            for lank in lankar(rad):
                if not lank.bild:
                    continue
                url = urlsplit(lank.mal)
                if url.scheme or url.netloc:
                    continue
                mal = normalisera(f"{PurePosixPath(sokvag).parent}/{unquote(url.path)}") or ""
                if not mal.startswith(forvantad):
                    fynd.append(f"{sokvag}:{nr}: bilden ska ligga i {forvantad}: {lank.mal}")
    return fynd


def main() -> int:
    return rapportera(kontrollera())


if __name__ == "__main__":
    sys.exit(main())
