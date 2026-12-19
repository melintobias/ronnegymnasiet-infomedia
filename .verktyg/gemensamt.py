"""Gemensamma funktioner för kontrollerna i `.verktyg/`.

Kontrollerna läser bara filer som Git spårar, så att resultatet blir detsamma
lokalt och i CI. Varje kontroll skriver fynd som `fil:rad: meddelande` och
avslutar med felkod 1 om den hittar något.
"""

from __future__ import annotations

import re
import subprocess
import sys
import unicodedata
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
MOMENTKATALOG = re.compile(r"^\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*$")
# Ett kodblock kan stå indraget, i ett blockcitat eller direkt efter en listmarkör.
CITAT = re.compile(r"^(?:\s*>)+")
STAKET = re.compile(r"^\s*(?:(?:[-*+]|\d+[.)])\s+)*(`{3,}(?=[^`]*$)|~{3,})")
STAKETSLUT = re.compile(r"^\s*(`{3,}|~{3,})\s*$")
RUBRIK = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$")


def utf8_utskrift() -> None:
    """Skriv ut UTF-8 även i konsoler med annan teckenkodning (Windows)."""
    for strom in (sys.stdout, sys.stderr):
        if hasattr(strom, "reconfigure"):
            strom.reconfigure(encoding="utf-8")


def sparade_filer(rot: Path = ROOT) -> list[str]:
    """Sökvägar (POSIX, relativa till roten) för filer som Git spårar."""
    utdata = subprocess.run(
        ["git", "ls-files", "-z"], cwd=rot, check=True, capture_output=True
    ).stdout.decode("utf-8")
    return sorted(p for p in utdata.split("\0") if p and (rot / p).exists())


def sparade_kataloger(filer: list[str]) -> set[str]:
    kataloger = {""}
    for fil in filer:
        kataloger.update(str(p) for p in PurePosixPath(fil).parents if str(p) != ".")
    return kataloger


def ar_kurs(katalog: str) -> bool:
    """Alla kataloger i roten som inte är dolda är kurser eller `extra`."""
    return bool(katalog) and not katalog.startswith(".")


def kurs(sokvag: str) -> str | None:
    """Kursen (eller `extra`) som en fil hör till, eller None."""
    delar = PurePosixPath(sokvag).parts
    return delar[0] if len(delar) > 1 and ar_kurs(delar[0]) else None


def kurskataloger(filer: list[str]) -> list[str]:
    return sorted({k for k in map(kurs, filer) if k})


def normalisera(sokvag: str) -> str | None:
    """Slår ihop `..` och `.` i en POSIX-sökväg; None om den lämnar roten."""
    delar: list[str] = []
    for del_ in sokvag.split("/"):
        if del_ == "..":
            if not delar:
                return None
            delar.pop()
        elif del_ not in ("", "."):
            delar.append(del_)
    return "/".join(delar)


def ar_kursdokument(sokvag: str) -> bool:
    """Kursdokument ska ha metadatablock: Markdown i en kurs eller i `extra/`,
    utom översikter (`README.md`) och filer under `kod/`."""
    delar = PurePosixPath(sokvag).parts
    return (
        kurs(sokvag) is not None
        and sokvag.endswith(".md")
        and delar[-1] != "README.md"
        and "kod" not in delar
        and not delar[1].startswith(".")
    )


def ar_oversikt(sokvag: str) -> bool:
    """`README.md` för en kurs, ett spår, ett moment eller en grupp i `extra/`."""
    delar = PurePosixPath(sokvag).parts
    return (
        kurs(sokvag) is not None
        and delar[-1] == "README.md"
        and "kod" not in delar
        and not delar[1].startswith(".")
    )


def momentkatalog(sokvag: str) -> str | None:
    """Närmaste katalog med nummerprefix ovanför filen, eller gruppen i `extra/`."""
    delar = PurePosixPath(sokvag).parts[:-1]
    if delar and delar[0] == "extra":
        return delar[1] if len(delar) > 1 else None
    for katalog in reversed(delar):
        if MOMENTKATALOG.match(katalog):
            return katalog
    return None


# --- Frontmatter ---------------------------------------------------------


class FrontmatterFel(ValueError):
    def __init__(self, rad: int, meddelande: str):
        super().__init__(meddelande)
        self.rad = rad


def _skalar(varde: str, rad: int, i_lista: bool = False) -> str:
    """Ett värde på en rad. Det som YAML skulle tolka annorlunda eller
    underkänna utan citattecken ger ett fel."""
    varde = varde.strip()
    if re.fullmatch(r"'(?:[^']|'')*'", varde):
        return varde[1:-1].replace("''", "'")
    if re.fullmatch(r'"[^"\\]*"', varde):
        return varde[1:-1]
    if (
        not varde
        or varde[0] in ",[]{}#&*!|>'\"%@`"
        or re.match(r"[-?:](?:\s|$)", varde)
        or re.search(r":(?:\s|$)|\s#", varde)
        or (i_lista and re.search(r"[\[\]{}]", varde))
    ):
        raise FrontmatterFel(rad, f"värdet {varde!r} är inte giltig YAML utan (korrekta) citattecken")
    return varde


def tolka_frontmatter(rader: list[str], forsta_rad: int = 2) -> dict:
    """Tolkar den delmängd av YAML som metadatablocket använder:
    skalärer, flödeslistor (`[a, b]`) och listor av enkla objekt."""
    resultat: dict = {}
    i = 0
    while i < len(rader):
        rad = rader[i]
        nr = forsta_rad + i
        if not rad.strip():
            i += 1
            continue
        m = re.match(r"^([^\s:#][^:]*):(?:\s+(.*))?$", rad)
        if not m:
            raise FrontmatterFel(nr, f"kan inte tolka raden {rad.strip()!r}")
        nyckel, varde = m.group(1), (m.group(2) or "").strip()
        if nyckel in resultat:
            raise FrontmatterFel(nr, f"fältet {nyckel} förekommer flera gånger")
        i += 1
        if varde.startswith("["):
            if not varde.endswith("]"):
                raise FrontmatterFel(nr, f"listan i {nyckel} avslutas inte på samma rad")
            inre = varde[1:-1].strip()
            resultat[nyckel] = [_skalar(v, nr, True) for v in inre.split(",")] if inre else []
        elif varde:
            resultat[nyckel] = _skalar(varde, nr)
        else:
            poster: list[dict] = []
            while i < len(rader) and (rader[i].startswith(" ") or not rader[i].strip()):
                rad = rader[i]
                nr = forsta_rad + i
                i += 1
                if not rad.strip():
                    continue
                m = re.match(r"^  (- |  )([^\s:][^:]*):\s+(.*)$", rad)
                if not m:
                    raise FrontmatterFel(nr, f"kan inte tolka raden {rad.strip()!r}")
                if m.group(1) == "- ":
                    poster.append({})
                elif not poster:
                    raise FrontmatterFel(nr, "listposten saknar inledande '-'")
                poster[-1][m.group(2)] = _skalar(m.group(3), nr)
            resultat[nyckel] = poster
    return resultat


# --- Markdown ------------------------------------------------------------


@dataclass
class Rubrik:
    rad: int
    niva: int
    text: str


@dataclass
class Dokument:
    sokvag: str
    text: str
    rot: Path = field(default=ROOT, repr=False)

    @classmethod
    def las(cls, sokvag: str, rot: Path = ROOT) -> Dokument:
        return cls(sokvag, (rot / sokvag).read_bytes().decode("utf-8"), rot)

    @cached_property
    def rader(self) -> list[str]:
        return self.text.splitlines()

    @cached_property
    def frontmatter_slut(self) -> int:
        """Index för raden efter metadatablocket, eller 0 om blocket saknas."""
        if not self.rader or self.rader[0] != "---":
            return 0
        for i in range(1, len(self.rader)):
            if self.rader[i] == "---":
                return i + 1
        return 0

    @property
    def har_frontmatter(self) -> bool:
        return self.frontmatter_slut > 0

    def frontmatter(self) -> dict:
        if self.text.startswith("\ufeff"):
            raise FrontmatterFel(1, "filen inleds med BOM; spara den som UTF-8 utan BOM")
        if not self.har_frontmatter:
            raise FrontmatterFel(1, "metadatablock saknas")
        return tolka_frontmatter(self.rader[1 : self.frontmatter_slut - 1])

    @cached_property
    def prosarader(self) -> list[tuple[int, str]]:
        """(radnummer, rad) utanför metadatablock, kodblock och HTML-kommentarer."""
        resultat = []
        staket = None
        staket_i_citat = False
        i_kommentar = False
        for i in range(self.frontmatter_slut, len(self.rader)):
            rad = self.rader[i]
            citat = CITAT.match(rad)
            utan_citat = rad[citat.end() :] if citat else rad
            if staket and staket_i_citat and not citat:
                staket = None  # Blockcitatet är slut, och då även kodblocket.
            if staket:
                m = STAKETSLUT.match(utan_citat if staket_i_citat else rad)
                if m and m.group(1)[0] == staket[0] and len(m.group(1)) >= len(staket):
                    staket = None
                continue
            if i_kommentar:
                if "-->" in rad:
                    i_kommentar = False
                continue
            m = STAKET.match(utan_citat)
            if m:
                staket = m.group(1)
                staket_i_citat = citat is not None
                continue
            if rad.lstrip().startswith("<!--") and "-->" not in rad:
                i_kommentar = True
                continue
            resultat.append((i + 1, rad))
        return resultat

    @cached_property
    def rubriker(self) -> list[Rubrik]:
        resultat = []
        for nr, rad in self.prosarader:
            m = RUBRIK.match(rad)
            if m:
                resultat.append(Rubrik(nr, len(m.group(1)), (m.group(2) or "").strip()))
        return resultat

    @cached_property
    def ankare(self) -> set[str]:
        """Ankare som GitHub skapar för rubrikerna, plus uttryckliga `id` och `name`."""
        antal: dict[str, int] = {}
        resultat = set()
        for rubrik in self.rubriker:
            bas = rubrikankare(rubrik.text)
            n = antal.get(bas, 0)
            resultat.add(bas if n == 0 else f"{bas}-{n}")
            antal[bas] = n + 1
        for _, rad in self.prosarader:
            resultat.update(re.findall(r"<[a-zA-Z][^>]*\s(?:id|name)=\"([^\"]+)\"", rad))
        return resultat


def ren_text(markdown: str) -> str:
    """Den synliga texten i en rad med Markdown på radnivå."""
    # Kodspannens innehåll är ordagrant och skyddas från övriga ersättningar.
    kodspann: list[str] = []

    def skydda(m: re.Match[str]) -> str:
        kodspann.append(m.group(2))
        return f"\ue000{len(kodspann) - 1}\ue001"

    text = re.sub(r"(?<!`)(`+)(?!`)(.*?)(?<!`)\1(?!`)", skydda, markdown)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\[[^\]]*\]", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"(\*+|(?<![\w])_+|_+(?![\w]))", "", text)
    text = re.sub(r"\\(.)", r"\1", text)
    return re.sub("\ue000(\\d+)\ue001", lambda m: kodspann[int(m.group(1))], text)


def rubrikankare(rubrik: str) -> str:
    """GitHubs ankare för en rubrik: gemener, bara bokstäver, tecken som
    kombineras, siffror, understreck, bindestreck och mellanslag, där
    mellanslag blir bindestreck."""
    text = ren_text(rubrik).strip().lower()
    behall = []
    for tecken in text:
        kategori = unicodedata.category(tecken)
        if kategori[0] in "LM" or kategori in {"Nd", "Pc"} or tecken in "- ":
            behall.append(tecken)
    return "".join(behall).replace(" ", "-")


def hitta_slut(rad: str, start: int, oppna: str, stang: str) -> int:
    """Index för tecknet som stänger det som öppnas vid start, annars -1."""
    djup = 0
    i = start
    while i < len(rad):
        tecken = rad[i]
        if tecken == "\\":
            i += 2
            continue
        if tecken == "`" and oppna == "[":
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


@dataclass
class Lank:
    kolumn: int
    text: str
    mal: str
    bild: bool


def lankar(rad: str):
    """Ger länkar och bilder i en rad, utanför kodspann."""
    m = re.match(r"^ {0,3}\[(?!\^)([^\]]+)\]:\s*<?([^\s>]+)>?", rad)
    if m:
        yield Lank(0, m.group(1), m.group(2), False)
        return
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
        if tecken == "[" and not rad.startswith("[^", i):
            text_slut = hitta_slut(rad, i, "[", "]")
            if text_slut != -1 and rad[text_slut + 1 : text_slut + 2] == "(":
                url_slut = hitta_slut(rad, text_slut + 1, "(", ")")
                if url_slut != -1:
                    mal = rad[text_slut + 2 : url_slut].strip()
                    if mal.startswith("<"):
                        mal = mal[1 : mal.find(">")] if ">" in mal else mal[1:]
                    else:
                        mal = mal.split(" ")[0]
                    bild = i > 0 and rad[i - 1] == "!"
                    yield Lank(i - 1 if bild else i, rad[i + 1 : text_slut], mal, bild)
                    # Fortsätt inuti länktexten, där en bild kan stå.
                    i += 1
                    continue
        if tecken == "<":
            m = re.match(r"<(?:img|a)\b[^>]*?\s(src|href)=\"([^\"]+)\"", rad[i:])
            if m:
                yield Lank(i, "", m.group(2), m.group(1) == "src")
                i += m.end()
                continue
        i += 1


def rapportera(fynd: list[str]) -> int:
    utf8_utskrift()
    if fynd:
        print("\n".join(fynd))
        return 1
    return 0
