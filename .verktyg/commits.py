"""Kontrollerar commitmeddelanden enligt `Commits` i CONTRIBUTING.md.

Användning från repots rot:

    python .verktyg/commits.py [<från>..<till>]

Utan intervall kontrolleras commits som ska pushas (`PRE_COMMIT_FROM_REF` och
`PRE_COMMIT_TO_REF` från prek) och annars commits på `HEAD` som saknas på
`origin/main`. Varje commit utom merge-commits ska följa Conventional Commits
med en typ från `git-conventional-commits.yaml`. Ett scope består av
kursförkortning och kursnivå (`webutv1`) eller `extra`, eventuellt följt av
en momentförkortning (`webutv1,html`), enligt tabellerna i CONTRIBUTING.md.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

from gemensamt import ROOT, kurskataloger, rapportera, sparade_filer

NOLLOR = re.compile(r"^0+$")
RUBRIK = re.compile(r"^(?P<typ>[a-z]+)(?:\((?P<scope>[^()\s]*)\))?(?P<bryt>!)?: (?P<text>\S.*)$")


def commit_typer(rot: Path) -> set[str]:
    """Typerna under `convention.commitTypes` i `git-conventional-commits.yaml`."""
    typer = set()
    inne = False
    for rad in (rot / "git-conventional-commits.yaml").read_text(encoding="utf-8").splitlines():
        if rad.strip() == "commitTypes:" and rad.startswith("  ") and not rad.startswith("   "):
            inne = True
            continue
        if inne:
            m = re.match(r"^    - ([a-z]+)", rad)
            if not m:
                break
            typer.add(m.group(1))
    return typer


def tabeller(rot: Path) -> tuple[dict[str, str], set[str]]:
    """Kursförkortningar (kursnamn i gemener → förkortning) och momentförkortningar."""
    text = (rot / "CONTRIBUTING.md").read_text(encoding="utf-8")
    avsnitt = text.split("\n## Commits", 1)[1].split("\n## ", 1)[0]
    kurser: dict[str, str] = {}
    moment: set[str] = set()
    rubrik = None
    for rad in avsnitt.splitlines():
        celler = [c.strip() for c in rad.strip().strip("|").split("|")] if rad.startswith("|") else []
        if len(celler) != 2 or set(celler[0]) <= set("-: "):
            continue
        if celler[1] == "Förkortning":
            rubrik = celler[0]
            continue
        forkortning = celler[1].strip("`")
        if rubrik == "Kurs":
            kurser[celler[0].lower()] = forkortning
        elif rubrik == "Moment":
            moment.add(forkortning)
    return kurser, moment


def tillatna_kurser(rot: Path) -> set[str]:
    kurser, _ = tabeller(rot)
    resultat = {"extra"}
    for katalog in kurskataloger(sparade_filer(rot)):
        m = re.match(r"^(.*)-(\d+)$", katalog)
        if m and m.group(1) in kurser:
            resultat.add(kurser[m.group(1)] + m.group(2))
    return resultat


def kontrollera_rubrik(rubrik: str, typer: set[str], kurser: set[str], moment: set[str]) -> str | None:
    m = RUBRIK.match(rubrik)
    if not m:
        return "följer inte Conventional Commits, till exempel 'docs(webutv1,html): uppdatera ...'"
    if m.group("typ") not in typer:
        return f"okänd typ {m.group('typ')}; tillåtna typer: {', '.join(sorted(typer))}"
    scope = m.group("scope")
    if scope is None:
        return None
    delar = scope.split(",")
    if delar[0] not in kurser:
        return f"okänd kurs i scope: {delar[0]}; tillåtna: {', '.join(sorted(kurser))}"
    if len(delar) > 2:
        return f"scope ska vara kurs eller kurs,moment: {scope}"
    if len(delar) == 2 and delar[1] not in moment:
        return f"okänd momentförkortning i scope: {delar[1]}; lägg till den i tabellen i CONTRIBUTING.md"
    return None


def intervall(argument: list[str], rot: Path) -> str | None:
    if argument:
        return argument[0]
    fran = os.environ.get("PRE_COMMIT_FROM_REF", "")
    till = os.environ.get("PRE_COMMIT_TO_REF", "")
    if fran and till and not NOLLOR.match(fran) and not NOLLOR.match(till):
        if finns(fran, rot) and finns(till, rot):
            return f"{fran}..{till}"
    return "origin/main..HEAD" if finns("origin/main", rot) else None


def finns(ref: str, rot: Path) -> bool:
    svar = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"], cwd=rot, capture_output=True
    )
    return svar.returncode == 0


def kontrollera(argument: list[str], rot: Path = ROOT) -> list[str]:
    omfang = intervall(argument, rot)
    if omfang is None:
        return []
    utdata = subprocess.run(
        ["git", "log", "--no-merges", "--format=%h%x00%s", omfang],
        cwd=rot, check=True, capture_output=True,
    ).stdout.decode("utf-8")
    typer = commit_typer(rot)
    kurser = tillatna_kurser(rot)
    _, moment = tabeller(rot)
    fynd = []
    for rad in utdata.splitlines():
        sha, rubrik = rad.split("\0", 1)
        fel = kontrollera_rubrik(rubrik, typer, kurser, moment)
        if fel:
            fynd.append(f"{sha} {rubrik}: {fel}")
    return fynd


def main() -> int:
    return rapportera(kontrollera(sys.argv[1:]))


if __name__ == "__main__":
    sys.exit(main())
