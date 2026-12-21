"""Kontrollerar metadatablocket enligt `Metadata` i CONTRIBUTING.md.

Användning från repots rot:

    python .verktyg/metadata.py

Varje kursdokument ska inledas med ett metadatablock med tillåtna fält och
värden. `kurs` och `moment` ska stämma med sökvägen och huvudrubriken med
`titel`. Författarna sorteras inom varje roll efter efternamn och sedan
förnamn i svensk bokstavsordning. En översikt (`README.md`) får ha ett metadatablock. `typ` är då
`planering` i kursens översikt och utelämnas i övriga. Uppgifterna i blocket
visas av webbplatsen och upprepas inte i en metadatarad under huvudrubriken.
"""

from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path, PurePosixPath

from gemensamt import (
    ROOT,
    Dokument,
    FrontmatterFel,
    ar_kursdokument,
    ar_oversikt,
    momentkatalog,
    rapportera,
    sparade_filer,
)

FALT = {"titel", "kurs", "moment", "typ", "författare", "taggar", "licens"}
OBLIGATORISKA = ("titel", "kurs", "typ", "författare", "licens")
TYPER = ("genomgång", "uppgift", "övning", "instuderingsfrågor", "bedömningsstöd", "planering")
# SPDX-beteckningar. Webbplatsen härleder licensens adress från beteckningen.
LICENSER = ("CC-BY-NC-SA-4.0", "CC-BY-SA-4.0", "CC-BY-NC-4.0", "CC-BY-NC-SA-3.0")
FORFATTARFALT = {"namn", "github", "roll"}
ROLLER = ("original", "revision", "bidrag")
GITHUBNAMN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$")
# Den tidigare synliga raden, som `_Kurs · Moment 1 · Namn_`.
METADATARAD = re.compile(r"^_.* · .*_\s*$")
ALFABET = "abcdefghijklmnopqrstuvwxyzåäö"


def svensk_ordning(text: str) -> tuple[tuple[int, int], ...]:
    """Sorteringsnyckel i svensk bokstavsordning: Å, Ä och Ö efter Z, É som E."""
    nyckel = []
    for tecken in text.casefold():
        delar = tecken if tecken in "åäö" else unicodedata.normalize("NFD", tecken)
        for del_ in delar:
            if unicodedata.combining(del_):
                continue
            nyckel.append((1, ALFABET.index(del_)) if del_ in ALFABET else (0, ord(del_)))
    return tuple(nyckel)


def namnordning(namn: str) -> tuple:
    """Efternamn och sedan förnamn. Ett ensamt namn sorteras som efternamn."""
    *fornamn, efternamn = namn.split()
    return svensk_ordning(efternamn), svensk_ordning(" ".join(fornamn))


def kontrollera_rad(dok: Dokument) -> list[str]:
    """Uppgifterna i blocket ska inte upprepas direkt under huvudrubriken."""
    rubrik = next((r.rad for r in dok.rubriker if r.niva == 1), None)
    if rubrik is None:
        return []
    for i, rad in enumerate(dok.rader[rubrik:], rubrik + 1):
        if rad.strip():
            if METADATARAD.match(rad):
                return [f"{dok.sokvag}:{i}: metadataraden ska tas bort, uppgifterna anges bara i metadatablocket"]
            break
    return []


def kontrollera_dokument(rot: Path, sokvag: str) -> list[str]:
    dok = Dokument.las(sokvag, rot)
    oversikt = ar_oversikt(sokvag)
    if oversikt and not dok.har_frontmatter:
        return kontrollera_rad(dok)
    try:
        data = dok.frontmatter()
    except FrontmatterFel as fel:
        return [f"{sokvag}:{fel.rad}: {fel}"]
    fynd = []

    def fel(meddelande: str, rad: int = 1) -> None:
        fynd.append(f"{sokvag}:{rad}: {meddelande}")

    if oversikt and set(data) == {"licens"}:
        if data["licens"] not in LICENSER:
            fel(f"licens {data['licens']} är inte tillåten; tillåtna värden: {', '.join(LICENSER)}")
        return fynd + kontrollera_rad(dok)

    for nyckel in sorted(set(data) - FALT):
        fel(f"okänt fält {nyckel}")
    delar = PurePosixPath(sokvag).parts
    kursoversikt = oversikt and len(delar) == 2 and delar[0] != "extra"
    for nyckel in OBLIGATORISKA:
        if nyckel == "typ" and oversikt and not kursoversikt:
            continue
        if not data.get(nyckel):
            fel(f"fältet {nyckel} saknas")
    if fynd:
        return fynd

    if data["kurs"] != delar[0]:
        fel(f"kurs ska vara {delar[0]}, inte {data['kurs']}")
    moment = momentkatalog(sokvag)
    if moment is None and "moment" in data:
        fel("fältet moment ska utelämnas för dokument utanför ett moment")
    elif moment is not None and data.get("moment") != moment:
        fel(f"moment ska vara {moment}, inte {data.get('moment')}")
    if kursoversikt and data["typ"] != "planering":
        fel("typ ska vara planering i kursens översikt")
    elif oversikt and not kursoversikt and "typ" in data:
        fel("fältet typ ska utelämnas i översikter för spår, moment och grupper")
    elif not oversikt and data["typ"] not in TYPER:
        fel(f"typ {data['typ']} är inte tillåten; tillåtna värden: {', '.join(TYPER)}")
    if data["licens"] not in LICENSER:
        fel(f"licens {data['licens']} är inte tillåten; tillåtna värden: {', '.join(LICENSER)}")
    if "taggar" in data and not isinstance(data["taggar"], list):
        fel("taggar ska vara en lista")
    if not isinstance(data["titel"], str):
        fel("titel ska vara text")

    personer = data["författare"]
    if not isinstance(personer, list):
        fel("författare ska vara en lista")
        return fynd
    for person in personer:
        if set(person) - FORFATTARFALT or not person.get("namn"):
            fel(f"författare ska ha fälten namn, github och roll: {person}")
        if person.get("roll") not in ROLLER:
            fel(f"roll ska vara original, revision eller bidrag: {person.get('namn')}")
        if "github" in person and not GITHUBNAMN.match(person["github"]):
            fel(f"ogiltigt GitHub-namn: {person['github']}")
    if not any(p.get("roll") == "original" for p in personer):
        fel("minst en författare ska ha rollen original")
    if fynd:
        return fynd
    for roll in ROLLER:
        namn = [p["namn"] for p in personer if p["roll"] == roll]
        if namn != sorted(namn, key=namnordning):
            fel(f"författarna med rollen {roll} ska sorteras efter efternamn och förnamn: {', '.join(sorted(namn, key=namnordning))}")
    if fynd:
        return fynd

    # Huvudrubriken följer direkt efter blocket.
    efter = [(i + 1, r) for i, r in enumerate(dok.rader) if i >= dok.frontmatter_slut and r.strip()]
    if not efter or efter[0][1] != f"# {data['titel']}":
        rad = efter[0][0] if efter else dok.frontmatter_slut
        fel(f"huvudrubriken ska vara '# {data['titel']}' direkt efter metadatablocket", rad)
        return fynd
    return kontrollera_rad(dok)


def kontrollera(rot: Path = ROOT) -> list[str]:
    fynd = []
    for sokvag in sparade_filer(rot):
        if ar_kursdokument(sokvag) or ar_oversikt(sokvag):
            fynd += kontrollera_dokument(rot, sokvag)
    return fynd


def main() -> int:
    return rapportera(kontrollera())


if __name__ == "__main__":
    sys.exit(main())
