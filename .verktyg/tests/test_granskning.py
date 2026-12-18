"""Tester för utgångskoder, `extra/`, länkmarkörer och gränsfall i tolkningen."""

from __future__ import annotations

import sys

import pytest

import commits
import gemensamt
import interna_lankar
import lankmarkorer
import las_mer
import metadata
import namn
import oversikter
import register
from conftest import DOKUMENT

DOK = "webbutveckling-1/02-html-grunder/html.md"
MOMENT = "webbutveckling-1/02-html-grunder/README.md"
REG = ".docs/framstegssparare/register/webbutveckling-1.json"
EXTRA = "extra/git/git.md"


@pytest.fixture
def extra(repo):
    """Testrepot med en grupp i `extra/`."""
    repo.skriv("extra/README.md", "# Extra\n\nKursöverskridande material.\n")
    repo.skriv(
        "extra/git/README.md",
        "# Git\n\n_Extra · Git_\n\n## Innehåll\n\n- [Git](git.md) (genomgång)\n\n"
        "## Läs mer\n\n### Dokument\n\n- 📖 [Git](https://git-scm.com/) är Gits webbplats.\n",
    )
    text = DOKUMENT.replace("kurs: webbutveckling-1", "kurs: extra").replace("moment: 02-html-grunder", "moment: git")
    text = text.replace("_Webbutveckling 1 · Moment 2 · HTML-grunder · ", "_Extra · Git · ")
    text = text.replace("för momentet", "för gruppen").replace("i momentets", "i gruppens")
    repo.skriv(EXTRA, text)
    return repo


# --- Utgångskoder -----------------------------------------------------------


def test_rapportera(capsys):
    assert gemensamt.rapportera([]) == 0
    assert gemensamt.rapportera(["a.md:1: fel"]) == 1
    assert "a.md:1: fel" in capsys.readouterr().out


@pytest.mark.parametrize("modul", [interna_lankar, las_mer, metadata, namn, oversikter, register, commits])
def test_main_ger_felkod_vid_fynd(modul, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["kontroll"])
    monkeypatch.setattr(modul, "kontrollera", lambda *_: ["fel"])
    assert modul.main() == 1
    monkeypatch.setattr(modul, "kontrollera", lambda *_: [])
    assert modul.main() == 0


# --- Länkmarkörer -----------------------------------------------------------


@pytest.fixture
def markorer(repo, monkeypatch):
    monkeypatch.setattr(lankmarkorer, "ROOT", repo.rot.resolve())

    def kor(*argument: str) -> int:
        monkeypatch.setattr(sys, "argv", ["lankmarkorer.py", *argument])
        return lankmarkorer.main()

    return kor


def test_markorer_check(repo, markorer, capsys):
    assert markorer("--check") == 0
    repo.ersatt(DOK, "📖 [MDN]", "[MDN]")
    fore = repo.las(DOK)
    assert markorer("--check") == 1
    assert f"{DOK}:22: 📖 MDN" in capsys.readouterr().out
    assert repo.las(DOK) == fore


def test_markorer_skrivs(repo, markorer):
    repo.ersatt(DOK, "📖 [MDN]", "[MDN]")
    assert markorer() == 0
    assert "📖 [MDN]" in repo.las(DOK)
    assert markorer("--check") == 0


def test_markorer_ignorerar_kodblock_och_ospårade_filer(repo, markorer):
    repo.ersatt(DOK, "## Element\n", "## Element\n\n> ```\n> [x](https://a.se)\n> ```\n")
    katalog = repo.rot / "webbutveckling-1/02-html-grunder"
    (katalog / "utkast.md").write_text("Valfri fördjupning. [x](https://a.se)\n", encoding="utf-8")
    repo.ersatt("webbutveckling-1/README.md", "Planering_\n", "Planering_\n\n[HTML](02-html-grunder/html.md)\n")
    assert markorer("--check") == 0


def test_markorer_egna_dokument_i_planeringens_resurskolumn(repo, markorer):
    fil = "webbutveckling-1/README.md"
    lank = "[HTML](02-html-grunder/html.md)"
    tabell = "| Vecka | Moment | Filmer och länkar |\n| --- | --- | --- |\n"
    repo.ersatt(fil, "Planering_\n", f"Planering_\n\n{tabell}| 33 | {lank} | Film<br>{lank} |\n\n{lank}\n")
    assert markorer("--check") == 1
    assert markorer() == 0
    assert f"| 33 | {lank} | Film<br>📄 {lank} |\n\n{lank}\n" in repo.las(fil)
    assert markorer("--check") == 0


# --- Markdown ---------------------------------------------------------------


@pytest.mark.parametrize(
    ("rubrik", "ankare"),
    [
        ("Elementet `<section>`", "elementet-section"),
        ("Regeln `a * b` och `__init__`", "regeln-a--b-och-__init__"),
        ("Text <br> och *kursiv*", "text--och-kursiv"),
    ],
)
def test_kodspann_i_rubrik(rubrik, ankare):
    assert gemensamt.rubrikankare(rubrik) == ankare


@pytest.mark.parametrize(
    "block",
    [
        "10. Steg\n\n    ```html\n    KOD\n    ```\n",
        "> ```\n> KOD\n> ```\n",
        "> ```\n> KOD\n",
        "- ```html\n  KOD\n  ```\n",
        "````\n```\nKOD\n```\n````\n",
        "```\n```html\nKOD\n```\n",
    ],
)
def test_kodblock_ar_inte_prosa(block):
    rader = [rad for _, rad in gemensamt.Dokument("x.md", block + "\nEfter\n").prosarader]
    assert not any("KOD" in rad for rad in rader)
    assert "Efter" in rader


# --- Frontmatter ------------------------------------------------------------


@pytest.mark.parametrize("varde", ["HTML: en intro", "`a` i HTML", "a # b", "'a", "'a'b'", "- a", "[a, 'b, c']", "[a, ]", "@a"])
def test_ogiltig_yaml(varde):
    with pytest.raises(gemensamt.FrontmatterFel):
        gemensamt.tolka_frontmatter([f"titel: {varde}"])


@pytest.mark.parametrize(
    ("varde", "tolkat"),
    [("'HTML: en intro'", "HTML: en intro"), ("'a''b'", "a'b"), ('"`a`"', "`a`"), ("C# och a:b", "C# och a:b")],
)
def test_giltig_yaml(varde, tolkat):
    assert gemensamt.tolka_frontmatter([f"titel: {varde}"]) == {"titel": tolkat}


def test_bom_ger_begripligt_fel(repo):
    repo.skriv(DOK, "﻿" + repo.las(DOK))
    assert "BOM" in metadata.kontrollera(repo.rot)[0]


# --- extra/ och nya kurser ----------------------------------------------------


def test_extra_godkanns(extra):
    for kontroll in (interna_lankar, las_mer, metadata, namn, oversikter):
        assert kontroll.kontrollera(extra.rot) == []


def test_extra_kontrolleras(extra):
    extra.ersatt(EXTRA, "för gruppen", "för momentet")
    extra.ersatt(EXTRA, "moment: git", "moment: linux")
    extra.ersatt("extra/git/README.md", "_Extra · Git_", "_Git_")
    assert "för gruppen" in las_mer.kontrollera(extra.rot)[0]
    assert "moment ska vara git" in metadata.kontrollera(extra.rot)[0]
    assert "_Extra · Git_" in oversikter.kontrollera(extra.rot)[0]


def test_ny_kurs_kontrolleras(repo):
    repo.skriv("programmering-3/Fel Namn/x.md", "# X\n")
    assert any("programmering-3/Fel Namn/x.md" in f for f in metadata.kontrollera(repo.rot))
    assert any("programmering-3/: README.md saknas" in f for f in oversikter.kontrollera(repo.rot))
    assert any("programmering-3/Fel Namn/:" in f for f in namn.kontrollera(repo.rot))
    repo.skriv("ovrigt/x.txt", "x")
    assert any("ovrigt/: kurskatalogen ska heta" in f for f in namn.kontrollera(repo.rot))


# --- Övriga regler --------------------------------------------------------------


def test_metadatafel_om_personer_och_saknad_rad(repo):
    original = repo.las(DOK)
    for gammal, ny, fel in [
        ("roll: original", "roll: revision", "minst en författare"),
        ("github: ByHe", "github: By_He", "ogiltigt GitHub-namn"),
        ("_Webbutveckling 1 · ", "Webbutveckling 1 · ", "metadataraden ska vara"),
    ]:
        repo.skriv(DOK, original.replace(gammal, ny, 1))
        assert any(fel in f for f in metadata.kontrollera(repo.rot)), fel


@pytest.mark.parametrize(("mal", "godkand"), [("/README.md", False), ("../02-html-grunder/", True), ("a%20b.md", True), ("../../../x.md", False)])
def test_sokvagar_i_lankar(repo, mal, godkand):
    repo.skriv("webbutveckling-1/02-html-grunder/a b.md", "# A\n")
    repo.ersatt(DOK, "(#element)", f"({mal})")
    assert (interna_lankar.kontrollera(repo.rot) == []) is godkand


def test_spar_listar_moment(repo):
    repo.skriv("webbutveckling-1/php/README.md", "# PHP\n\n_Webbutveckling 1 · PHP_\n")
    repo.skriv(
        "webbutveckling-1/php/03-css/README.md",
        "# CSS\n\n_Webbutveckling 1 · PHP · Moment 3 · CSS_\n\n## Innehåll\n",
    )
    assert "länkar inte till webbutveckling-1/php/03-css/README.md" in oversikter.kontrollera(repo.rot)[0]
    repo.skriv("webbutveckling-1/php/README.md", "# PHP\n\n_Webbutveckling 1 · PHP_\n\n- [3 CSS](03-css/README.md)\n")
    assert oversikter.kontrollera(repo.rot) == []


def test_innehall_med_punktsokvag(repo):
    repo.ersatt(MOMENT, "(html.md)", "(./html.md)")
    assert oversikter.kontrollera(repo.rot) == []


def test_bild_utanfor_bildkatalogen(repo):
    repo.skriv("webbutveckling-1/02-html-grunder/bild.png", b"png")
    repo.ersatt(DOK, "## Element\n", "## Element\n\n![b](bild.png)\n")
    assert "bilden ska ligga i" in namn.kontrollera(repo.rot)[0]


@pytest.mark.parametrize(
    ("gammal", "ny", "fel"),
    [
        ('"läge": "i-repot"', '"läge": "utgår"', "utgår kräver anteckning"),
        ('"läge": "i-repot",\n      "repofil": "webbutveckling-1/02-html-grunder/html.md",', '"läge": "i-repot",', "i-repot kräver repofil"),
        ('"url": "https://example.com/html"', '"url": "https://a.se", "fil": "README.md"', "antingen fil eller url"),
        ('"url": "https://example.com/html"', '"url": "https://a.se", "sida": 1', "okänt fält i källa: sida"),
        ('"typ": "Genomgång",', '"typ": "Genomgång", "barn": null,', "barn är ingen lista"),
        ('"typ": "Genomgång",', '"typ": "Genomgång", "avvikelse": {"bedömning": "Övrig", "tidpunkt": null},', "tidpunkt saknas"),
    ],
)
def test_fler_registerfel(repo, gammal, ny, fel):
    repo.ersatt(REG, gammal, ny)
    fynd = register.kontrollera(repo.rot)
    assert any(fel in f for f in fynd), fynd


def test_externt_kraver_kallrepo(repo):
    repo.ersatt(REG, '"läge": "i-repot"', '"läge": "externt"')
    repo.ersatt(REG, '[{"titel": "Original", "url": "https://example.com/html"}]', "[]")
    assert any("externt kräver källrepot" in f for f in register.kontrollera(repo.rot))


def test_commits_reserv_och_merge(repo, monkeypatch):
    monkeypatch.delenv("PRE_COMMIT_FROM_REF", raising=False)
    monkeypatch.delenv("PRE_COMMIT_TO_REF", raising=False)
    from conftest import git

    repo.commit("docs: bas")
    git(repo.rot, "update-ref", "refs/remotes/origin/main", "HEAD")
    git(repo.rot, "switch", "-q", "-c", "gren")
    repo.commit("docs: gren")
    git(repo.rot, "switch", "-q", "main")
    git(repo.rot, "merge", "-q", "--no-ff", "-m", "Merge branch 'gren'", "gren")
    assert commits.kontrollera([], repo.rot) == []
    repo.commit("Dåligt meddelande")
    repo.commit("docs: bra")
    fynd = commits.kontrollera([], repo.rot)
    assert len(fynd) == 1 and "Dåligt meddelande" in fynd[0]
