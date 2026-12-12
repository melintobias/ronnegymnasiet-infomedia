"""Kontrollerar avsnittet `Läs mer` enligt `Läs mer` i CONTRIBUTING.md.

Användning från repots rot:

    python .verktyg/las_mer.py

Avsnittet ska stå sist i dokumentet, före eventuella fotnoter, och bara ha
de tillåtna grupperna i rätt ordning. Grupperna får inte vara tomma, och alla
länkar utom inledningens ska stå i en grupp. När momentets (eller gruppens)
`README.md` har ett `Läs mer` ska avsnittet inledas med en hänvisning dit.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path, PurePosixPath

from gemensamt import ROOT, Dokument, ar_kursdokument, kurs, lankar, rapportera, sparade_filer

RUBRIK = "Läs mer"
GRUPPER = ("Filmer", "Dokument", "Kod och filer", "Externa resurser")
# Länkmålet i inledningen, vars formulering kontrolleras för sig.
HANVISNING = "README.md#läs-mer"
INLEDNING = (
    "Fler filmer och länkar för momentet finns under "
    "[`Läs mer`](README.md#läs-mer) i momentets `README.md`."
)
INLEDNING_EXTRA = INLEDNING.replace("momentet", "gruppen")
FOTNOT = re.compile(r"^\[\^[^\]]+\]:")


def kontrollera_dokument(rot: Path, sokvag: str) -> list[str]:
    dok = Dokument.las(sokvag, rot)
    fynd = []
    avsnitt = [r for r in dok.rubriker if r.niva == 2 and r.text == RUBRIK]
    if not avsnitt:
        return fynd
    if len(avsnitt) > 1:
        fynd.append(f"{sokvag}:{avsnitt[1].rad}: avsnittet {RUBRIK} förekommer flera gånger")
    start = avsnitt[0]
    efter = [r for r in dok.rubriker if r.rad > start.rad]
    senare = [r for r in efter if r.niva <= 2]
    if senare:
        fynd.append(f"{sokvag}:{senare[0].rad}: {RUBRIK} ska vara dokumentets sista avsnitt")
        efter = [r for r in efter if r.rad < senare[0].rad]

    forra = -1
    for rubrik in efter:
        if rubrik.niva != 3:
            continue
        if rubrik.text not in GRUPPER:
            fynd.append(
                f"{sokvag}:{rubrik.rad}: okänd grupp {rubrik.text!r}; tillåtna grupper: {', '.join(GRUPPER)}"
            )
            continue
        plats = GRUPPER.index(rubrik.text)
        if plats <= forra:
            fynd.append(f"{sokvag}:{rubrik.rad}: gruppen {rubrik.text} står i fel ordning")
        forra = max(forra, plats)

    # Fotnoter får stå efter avsnittet, men inget annat innehåll i en ny del.
    prosa = [(nr, rad) for nr, rad in dok.prosarader if nr > start.rad]
    sett_fotnot = False
    for nr, rad in prosa:
        if FOTNOT.match(rad):
            sett_fotnot = True
        elif sett_fotnot and rad.strip() and not rad.startswith((" ", "\t")):
            fynd.append(f"{sokvag}:{nr}: innehåll efter fotnoterna hör hemma före {RUBRIK}")
            break

    # Grupperna och deras innehåll, fram till fotnoterna eller nästa avsnitt.
    grupprader = {r.rad for r in efter if r.niva == 3}
    ovriga_rubriker = {r.rad for r in efter} - grupprader
    grupp = None
    innehall = dict.fromkeys(sorted(grupprader), False)
    for nr, rad in prosa:
        if FOTNOT.match(rad) or (senare and nr >= senare[0].rad):
            break
        if nr in grupprader:
            grupp = nr
        elif nr in ovriga_rubriker or not rad.strip():
            continue
        elif grupp:
            innehall[grupp] = True
        elif any(not lank.bild and lank.mal != HANVISNING for lank in lankar(rad)):
            fynd.append(f"{sokvag}:{nr}: länken ska stå i en av grupperna {', '.join(GRUPPER)}")
    for rubrik in efter:
        if innehall.get(rubrik.rad) is False:
            fynd.append(f"{sokvag}:{rubrik.rad}: gruppen {rubrik.text} är tom; ta bort rubriken")

    if ar_kursdokument(sokvag):
        inledning = INLEDNING_EXTRA if kurs(sokvag) == "extra" else INLEDNING
        readme = PurePosixPath(sokvag).parent / "README.md"
        if (rot / readme).exists() and any(
            r.niva == 2 and r.text == RUBRIK for r in Dokument.las(str(readme), rot).rubriker
        ):
            forsta = next(((nr, rad) for nr, rad in prosa if rad.strip()), None)
            if forsta is None or forsta[1].strip() != inledning:
                rad = forsta[0] if forsta else start.rad
                fynd.append(f"{sokvag}:{rad}: {RUBRIK} ska inledas med: {inledning}")
    return fynd


def kontrollera(rot: Path = ROOT) -> list[str]:
    fynd = []
    for sokvag in sparade_filer(rot):
        delar = PurePosixPath(sokvag).parts
        if sokvag.endswith(".md") and kurs(sokvag) and "kod" not in delar:
            fynd += kontrollera_dokument(rot, sokvag)
    return fynd


def main() -> int:
    return rapportera(kontrollera())


if __name__ == "__main__":
    sys.exit(main())
