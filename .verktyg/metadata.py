"""Kontrollerar metadatablocket enligt `Metadata` i CONTRIBUTING.md.

Användning från repots rot:

    python .verktyg/metadata.py

Varje kursdokument ska inledas med ett metadatablock med tillåtna fält och
värden. `kurs` och `moment` ska stämma med sökvägen, huvudrubriken med `titel`
och metadataraden under huvudrubriken med blocket. Kursens och momentets namn
i metadataraden hämtas från huvudrubriken i deras `README.md`.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path, PurePosixPath

from gemensamt import (
    ROOT,
    Dokument,
    FrontmatterFel,
    ar_kursdokument,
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
# bidrag visas inte i metadataraden.
ROLLER = ("original", "revision", "bidrag")
GITHUBNAMN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$")


def huvudrubrik(rot: Path, sokvag: str) -> str | None:
    fil = rot / sokvag
    if not fil.exists():
        return None
    dok = Dokument.las(sokvag, rot)
    for rubrik in dok.rubriker:
        if rubrik.niva == 1:
            return rubrik.text
    return None


def forfattare(post: dict) -> str:
    if post.get("github"):
        return f"[{post['namn']}](https://github.com/{post['github']})"
    return post["namn"]


def forvantad_rad(rot: Path, sokvag: str, data: dict) -> str | None:
    """Metadataraden som blocket ger, eller None om den inte kan härledas."""
    kurs = data["kurs"]
    delar = []
    if kurs == "extra":
        delar.append("Extra")
    else:
        namn = huvudrubrik(rot, f"{kurs}/README.md")
        if namn is None:
            return None
        delar.append(namn)
    moment = data.get("moment")
    if moment:
        katalog = PurePosixPath(sokvag).parent
        while katalog.name != moment:
            katalog = katalog.parent
        namn = huvudrubrik(rot, f"{katalog}/README.md")
        if namn is None:
            return None
        if kurs != "extra":
            delar.append(f"Moment {int(moment[:2])}")
        delar.append(namn)
    delar.append(data["typ"].capitalize())
    original = [forfattare(p) for p in data["författare"] if p.get("roll") == "original"]
    revision = [forfattare(p) for p in data["författare"] if p.get("roll") == "revision"]
    personer = " och ".join(original)
    if revision:
        personer += ", reviderad av " + " och ".join(revision)
    delar.append(personer)
    return "_" + " · ".join(delar) + "_"


def kontrollera_dokument(rot: Path, sokvag: str) -> list[str]:
    dok = Dokument.las(sokvag, rot)
    try:
        data = dok.frontmatter()
    except FrontmatterFel as fel:
        return [f"{sokvag}:{fel.rad}: {fel}"]
    fynd = []

    def fel(meddelande: str, rad: int = 1) -> None:
        fynd.append(f"{sokvag}:{rad}: {meddelande}")

    for nyckel in sorted(set(data) - FALT):
        fel(f"okänt fält {nyckel}")
    for nyckel in OBLIGATORISKA:
        if not data.get(nyckel):
            fel(f"fältet {nyckel} saknas")
    if fynd:
        return fynd

    delar = PurePosixPath(sokvag).parts
    if data["kurs"] != delar[0]:
        fel(f"kurs ska vara {delar[0]}, inte {data['kurs']}")
    moment = momentkatalog(sokvag)
    if moment is None and "moment" in data:
        fel("fältet moment ska utelämnas för dokument utanför ett moment")
    elif moment is not None and data.get("moment") != moment:
        fel(f"moment ska vara {moment}, inte {data.get('moment')}")
    if data["typ"] not in TYPER:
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

    # Huvudrubriken och metadataraden följer direkt efter blocket.
    efter = [(i + 1, r) for i, r in enumerate(dok.rader) if i >= dok.frontmatter_slut and r.strip()]
    if not efter or efter[0][1] != f"# {data['titel']}":
        rad = efter[0][0] if efter else dok.frontmatter_slut
        fel(f"huvudrubriken ska vara '# {data['titel']}' direkt efter metadatablocket", rad)
        return fynd
    forvantad = forvantad_rad(rot, sokvag, data)
    if forvantad is None:
        fel("metadataraden kan inte härledas: README.md för kursen eller momentet saknar huvudrubrik")
    elif len(efter) < 2 or efter[1][1] != forvantad:
        rad = efter[1][0] if len(efter) > 1 else efter[0][0]
        fel(f"metadataraden ska vara {forvantad}", rad)
    return fynd


def kontrollera(rot: Path = ROOT) -> list[str]:
    fynd = []
    for sokvag in sparade_filer(rot):
        if ar_kursdokument(sokvag):
            fynd += kontrollera_dokument(rot, sokvag)
    return fynd


def main() -> int:
    return rapportera(kontrollera())


if __name__ == "__main__":
    sys.exit(main())
