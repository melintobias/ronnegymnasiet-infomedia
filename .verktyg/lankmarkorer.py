"""Märker länkar i kursmaterialet enligt `Länkmarkörer` i CONTRIBUTING.md.

Användning från repots rot:

    python .verktyg/lankmarkorer.py [--check] [sökväg ...]

Utan sökvägar behandlas alla Markdown-filer som Git spårar i kurskatalogerna
och `extra/`. Med `--check`
ändras inga filer. Skriptet listar då omärkta länkar och avslutar med
felkod 1 om det finns några.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

from gemensamt import Dokument, kurs, rapportera, sparade_filer, utf8_utskrift

ROOT = Path(__file__).resolve().parent.parent

FILM = "🎞️"
PRESENTATION = "📊"
KOD = "💻"
DOKUMENTATION = "📖"
WEBB = "🌐"
EGET = "📄"
FORDJUPNING = "⭐"
TYPER = (FILM, PRESENTATION, KOD, DOKUMENTATION, WEBB, EGET)
RESURSKOLUMN = "Filmer och länkar"

FILMDOMANER = {"youtu.be", "youtube.com", "vimeo.com", "svtplay.se", "urplay.se"}
PRESENTATIONSDOMANER = {"slides.com", "prezi.com", "slideshare.net", "canva.com"}
KODDOMANER = {
    "github.com",
    "gitlab.com",
    "bitbucket.org",
    "gist.github.com",
    "raw.githubusercontent.com",
    "drive.google.com",
    "data.egyweb.se",
    "gitea.egyweb.se",
    "sourceforge.net",
    "npmjs.com",
    "pypi.org",
    "hub.docker.com",
    "codesandbox.io",
}
DOKUMENTATIONSDOMANER = {
    "developer.mozilla.org",
    "docs.oracle.com",
    "dev.java",
    "openjdk.org",
    "php.net",
    "php-fig.org",
    "svelte.dev",
    "kit.svelte.dev",
    "vite.dev",
    "git-scm.com",
    "docs.docker.com",
    "docs.github.com",
    "docs.gitea.com",
    "expressjs.com",
    "nodejs.org",
    "ejs.co",
    "sass-lang.com",
    "mariadb.com",
    "dev.mysql.com",
    "docs.phpmyadmin.net",
    "flask.palletsprojects.com",
    "docs.python.org",
    "peps.python.org",
    "pyjwt.readthedocs.io",
    "docs.astral.sh",
    "learn.microsoft.com",
    "code.visualstudio.com",
    "developer.android.com",
    "getbootstrap.com",
    "mermaid.js.org",
    "nginx.org",
    "docs.nginx.com",
    "httpd.apache.org",
    "curl.se",
    "w3.org",
    "drafts.csswg.org",
    "tc39.es",
    "rfc-editor.org",
    "unicode.org",
    "omg.org",
    "cheatsheetseries.owasp.org",
    "lejos.sourceforge.io",
    "wiki.manjaro.org",
    "wiki.archlinux.org",
}
DOKUMENTATIONSSOKVAGAR = {"mongodb.com": "/docs/"}
VERKTYG_PA_DOKUMENTATIONSDOMAN = {"validator.w3.org", "jigsaw.w3.org"}
FILANDELSER = {
    ".zip", ".rar", ".7z", ".tar", ".gz", ".jar", ".exe", ".msi",
    ".sql", ".json", ".csv", ".xml",
}
LOKALA = {"localhost", "127.0.0.1", "0.0.0.0"}

MARKOR_FORE = re.compile(
    "(?:" + "|".join(re.escape(t) for t in TYPER) + ")" + re.escape(FORDJUPNING) + "? $"
    "|" + re.escape(FORDJUPNING) + " $"
)
FORDJUPNINGSORD = re.compile(r"f[öo]rdjupning", re.IGNORECASE)
FRIVILLIG = re.compile(r"frivillig fördjupning:", re.IGNORECASE)
SJALVDEKLARERAD =re.compile(r"(valfri|frivillig) fördjupning", re.IGNORECASE)
PROFIL = re.compile(r"^https://github\.com/[A-Za-z0-9-]+/?$")


def doman(host: str) -> str:
    host = host.lower()
    return host[4:] if host.startswith("www.") else host


def matchar(host: str, domaner: set[str]) -> bool:
    return any(host == d or host.endswith("." + d) for d in domaner)


def fordjupningskataloger() -> set[Path]:
    """Kataloger vars dokument beskriver sig själva som valfri fördjupning."""
    kataloger = set()
    for sokvag in sparade_filer(ROOT):
        fil = ROOT / sokvag
        if not kurs(sokvag) or fil.suffix != ".md" or "kod" in sokvag.split("/"):
            continue
        if fil.name == "README.md":
            continue
        inledning = fil.read_text(encoding="utf-8").splitlines()[:30]
        if any(SJALVDEKLARERAD.search(rad) for rad in inledning):
            kataloger.add(fil.parent.resolve())
    return kataloger


def klassificera(url: str, text: str, fil: Path, valfria: set[Path]) -> str | None:
    """Returnerar markören för länken eller None om den inte ska märkas."""
    if url.startswith("mailto:") or PROFIL.match(url):
        return None
    delar = urlsplit(url)
    if delar.scheme in {"http", "https"}:
        host = doman(delar.hostname or "")
        if host in LOKALA:
            return None
        sokvag = delar.path.lower()
        if matchar(host, FILMDOMANER):
            typ = FILM
        elif host == "docs.google.com" and sokvag.startswith("/presentation"):
            typ = PRESENTATION
        elif matchar(host, PRESENTATIONSDOMANER):
            typ = PRESENTATION
        elif host in KODDOMANER:
            typ = KOD
        elif host in VERKTYG_PA_DOKUMENTATIONSDOMAN:
            typ = WEBB
        elif matchar(host, DOKUMENTATIONSDOMANER) or host.endswith(".spec.whatwg.org"):
            typ = DOKUMENTATION
        elif any(host == d and sokvag.startswith(p) for d, p in DOKUMENTATIONSSOKVAGAR.items()):
            typ = DOKUMENTATION
        elif Path(sokvag).suffix in FILANDELSER:
            typ = KOD
        else:
            typ = WEBB
        if FORDJUPNINGSORD.search(text):
            typ += FORDJUPNING
        return typ
    if delar.scheme:
        return None

    # Relativ länk eller ankare i samma dokument.
    mal = (fil.parent / unquote(delar.path)).resolve() if delar.path else fil.resolve()
    relativ = mal.relative_to(ROOT) if mal.is_relative_to(ROOT) else mal
    ar_dokument = mal.suffix.lower() == ".md" and "kod" not in relativ.parts
    if not ar_dokument:
        return KOD
    if FORDJUPNINGSORD.search(unquote(delar.fragment)):
        return FORDJUPNING
    malkatalog = mal.parent
    kalla = fil.resolve()
    if malkatalog in valfria and not any(kalla.is_relative_to(k) for k in valfria):
        return FORDJUPNING
    return None


def hitta_slut(rad: str, start: int, oppna: str, stang: str) -> int:
    """Index för parentesen som stänger den som öppnas vid start, annars -1."""
    djup = 0
    i = start
    while i < len(rad):
        tecken = rad[i]
        if tecken == "\\":
            i += 2
            continue
        if tecken == "`":
            slut = rad.find("`", i + 1)
            if slut == -1:
                return -1
            i = slut + 1
            continue
        if tecken == oppna:
            djup += 1
        elif tecken == stang:
            djup -= 1
            if djup == 0:
                return i
        i += 1
    return -1


def lankar(rad: str):
    """Ger (startindex, text, url) för länkar utanför kodspann."""
    i = 0
    while i < len(rad):
        tecken = rad[i]
        if tecken == "\\":
            i += 2
            continue
        if tecken == "`":
            n = len(rad[i:]) - len(rad[i:].lstrip("`"))
            slut = rad.find("`" * n, i + n)
            i = len(rad) if slut == -1 else slut + n
            continue
        if tecken == "<":
            m = re.match(r"<(https?://[^>\s]+)>", rad[i:])
            if m:
                yield i, m.group(1), m.group(1)
                i += m.end()
                continue
        if tecken == "[" and not rad.startswith("[^", i) and (i == 0 or rad[i - 1] != "!"):
            text_slut = hitta_slut(rad, i, "[", "]")
            if text_slut != -1 and rad[text_slut + 1 : text_slut + 2] == "(":
                url_slut = hitta_slut(rad, text_slut + 1, "(", ")")
                if url_slut != -1:
                    mal = rad[text_slut + 2 : url_slut].strip().split(" ")[0].strip("<>")
                    yield i, rad[i + 1 : text_slut], mal
                    i = url_slut + 1
                    continue
        i += 1


def kolumnstart(rad: str, kolumn: int) -> int:
    """Index där tabellcellen med numret kolumn börjar, eller radens längd."""
    streck = [m.start() for m in re.finditer(r"(?<!\\)\|", rad)]
    return streck[kolumn] if kolumn < len(streck) else len(rad)


def behandla(fil: Path, valfria: set[Path], kontroll: bool) -> list[str]:
    innehall = fil.read_bytes().decode("utf-8")
    rader = innehall.splitlines(keepends=True)
    fynd = []
    prosa = {nr for nr, _ in Dokument(str(fil), innehall).prosarader}
    resurskolumn = None
    for nr, rad in enumerate(rader):
        if not rad.startswith("|"):
            resurskolumn = None
        elif resurskolumn is None and fil.name == "README.md":
            celler = [cell.strip() for cell in rad.strip().strip("|").split("|")]
            if RESURSKOLUMN in celler:
                resurskolumn = celler.index(RESURSKOLUMN)
        if nr + 1 not in prosa or rad.lstrip().startswith("#"):
            continue
        ny = rad
        fordjupning_fran = FRIVILLIG.search(rad)
        for start, text, url in reversed(list(lankar(rad))):
            markor = klassificera(url, text, fil, valfria)
            if markor is None and resurskolumn is not None and not urlsplit(url).scheme:
                # Egna dokument märks bara bland planeringens filmer och länkar.
                if kolumnstart(rad, resurskolumn) < start < kolumnstart(rad, resurskolumn + 1):
                    markor = EGET
            if markor is None:
                continue
            if fordjupning_fran and start > fordjupning_fran.start() and FORDJUPNING not in markor:
                markor += FORDJUPNING
            befintlig = MARKOR_FORE.search(rad[:start])
            if befintlig:
                # Lägg bara till en saknad ⭐; befintliga markörer ändras inte.
                if FORDJUPNING in markor and FORDJUPNING not in befintlig.group():
                    if kontroll:
                        fynd.append(f"{fil.relative_to(ROOT).as_posix()}:{nr + 1}: {FORDJUPNING} saknas {text[:60]}")
                        continue
                    ny = ny[: start - 1] + FORDJUPNING + ny[start - 1 :]
                continue
            if kontroll:
                fynd.append(f"{fil.relative_to(ROOT).as_posix()}:{nr + 1}: {markor} {text[:60]}")
                continue
            ny = ny[:start] + markor + " " + ny[start:]
        if ny != rad:
            # En efterställd ⭐ flyttas fram till markören.
            ny = re.sub(
                r"(" + "|".join(re.escape(t) for t in TYPER) + r") (\[[^\n]*?\]\([^)\s]*\)) " + FORDJUPNING,
                lambda m: m.group(1) + FORDJUPNING + " " + m.group(2),
                ny,
            )
            fynd.append(f"{fil.relative_to(ROOT).as_posix()}:{nr + 1}")
            rader[nr] = ny
    if not kontroll and fynd:
        fil.write_bytes("".join(rader).encode("utf-8"))
    return fynd


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="ändra inga filer")
    parser.add_argument("sokvagar", nargs="*", type=Path)
    args = parser.parse_args()
    utf8_utskrift()
    filer = []
    for sokvag in args.sokvagar:
        sokvag = sokvag.resolve()
        filer += sorted(sokvag.rglob("*.md")) if sokvag.is_dir() else [sokvag]
    if not args.sokvagar:
        # Bara filer som Git spårar, så att resultatet blir detsamma i CI.
        filer = [ROOT / f for f in sparade_filer(ROOT) if f.endswith(".md") and kurs(f)]
    valfria = fordjupningskataloger()
    fynd = []
    for fil in filer:
        fynd += behandla(fil, valfria, args.check)
    if args.check:
        return rapportera(fynd)
    print(f"{len(fynd)} rader ändrade.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
