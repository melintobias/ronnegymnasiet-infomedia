"""Tester för kontrollerna i `.verktyg/`. Varje kontroll ska godkänna det
minimala kursmaterialet i `conftest.py` och hitta varje inplanterat fel."""

from __future__ import annotations

import pytest

import commits
import gemensamt
import interna_lankar
import las_mer
import metadata
import namn
import oversikter
import register

DOK = "webbutveckling-1/02-html-grunder/html.md"
MOMENT = "webbutveckling-1/02-html-grunder/README.md"
REG = ".docs/framstegssparare/register/webbutveckling-1.json"


@pytest.mark.parametrize("kontroll", [interna_lankar, las_mer, metadata, namn, oversikter, register])
def test_godkant_material(repo, kontroll):
    assert kontroll.kontrollera(repo.rot) == []


# --- Gemensamt ------------------------------------------------------------


@pytest.mark.parametrize(
    ("rubrik", "ankare"),
    [
        ("Hämta docker-lemp-v-2.x", "hämta-docker-lemp-v-2x"),
        ("Läs mer", "läs-mer"),
        ("Klasser och `objekt`", "klasser-och-objekt"),
        ("[Länk](x.md) i rubrik", "länk-i-rubrik"),
        ("Fråga 1: Vad är *HTML*?", "fråga-1-vad-är-html"),
        ("snake_case och C++", "snake_case-och-c"),
    ],
)
def test_rubrikankare(rubrik, ankare):
    assert gemensamt.rubrikankare(rubrik) == ankare


def test_dubbla_rubriker_far_suffix():
    dok = gemensamt.Dokument("x.md", "# A\n\n## Steg\n\n## Steg\n\n```\n# inte rubrik\n```\n")
    assert dok.ankare == {"a", "steg", "steg-1"}


def test_lankar_hoppar_over_kodspann():
    rad = "Se [a](a.md), `[b](b.md)` och ![bild](c.png) samt [^not]."
    assert [(l.mal, l.bild) for l in gemensamt.lankar(rad)] == [("a.md", False), ("c.png", True)]


def test_frontmatter_tolkas():
    data = gemensamt.tolka_frontmatter(DOKUMENT_RADER())
    assert data["taggar"] == ["html", "semantik"]
    assert data["författare"][1] == {"namn": "Tobias Melin", "github": "melintobias", "roll": "revision"}


def test_frontmatter_med_okand_syntax_underkanns():
    with pytest.raises(gemensamt.FrontmatterFel):
        gemensamt.tolka_frontmatter(["titel: A", "  konstigt"])


def DOKUMENT_RADER():
    from conftest import DOKUMENT

    rader = DOKUMENT.splitlines()
    return rader[1 : rader.index("---", 1)]


# --- K2 Interna länkar ------------------------------------------------------


def test_saknad_fil(repo):
    repo.ersatt(DOK, "[rubriken](#element)", "[rubriken](saknas.md)")
    assert "länken leder till en saknad fil: saknas.md" in interna_lankar.kontrollera(repo.rot)[0]


def test_saknat_ankare_i_annat_dokument(repo):
    repo.ersatt(DOK, "(README.md#läs-mer)", "(README.md#las-mer)")
    assert "ankaret saknas i " + MOMENT + ": #las-mer" in interna_lankar.kontrollera(repo.rot)[0]


def test_saknat_ankare_i_samma_dokument(repo):
    repo.ersatt(DOK, "(#element)", "(#elementen)")
    assert interna_lankar.kontrollera(repo.rot)


def test_ospårad_fil_raknas_som_saknad(repo):
    (repo.rot / "webbutveckling-1/02-html-grunder/lokal.md").write_text("# Lokal\n", encoding="utf-8")
    repo.ersatt(DOK, "(#element)", "(lokal.md)")
    assert interna_lankar.kontrollera(repo.rot)


def test_absolut_lank_till_repot(repo):
    repo.ersatt(
        DOK,
        "(#element)",
        "(https://github.com/melintobias/ronnegymnasiet-infomedia/blob/main/README.md)",
    )
    assert "relativ länk" in interna_lankar.kontrollera(repo.rot)[0]


def test_lankar_i_kodblock_ignoreras(repo):
    repo.ersatt(DOK, "## Element\n", "## Element\n\n```markdown\n[x](saknas.md)\n```\n")
    assert interna_lankar.kontrollera(repo.rot) == []


# --- K3 Metadata -------------------------------------------------------------


@pytest.mark.parametrize(
    ("gammal", "ny", "fel"),
    [
        ("typ: genomgång", "typ: föreläsning", "typ föreläsning är inte tillåten"),
        ("moment: 02-html-grunder", "moment: 03-css-grunder", "moment ska vara 02-html-grunder"),
        ("kurs: webbutveckling-1", "kurs: webbutveckling-2", "kurs ska vara webbutveckling-1"),
        ("titel: Introduktion till HTML\n", "", "fältet titel saknas"),
        ("taggar:", "nyckelord:", "okänt fält nyckelord"),
        ("licens: CC-BY-NC-SA-4.0\n", "", "fältet licens saknas"),
        ("licens: CC-BY-NC-SA-4.0", "licens: CC BY-NC-SA", "licens CC BY-NC-SA är inte tillåten"),
        ("roll: revision", "roll: granskare", "roll ska vara original, revision eller bidrag"),
        ("# Introduktion till HTML\n", "# HTML\n", "huvudrubriken ska vara"),
        ("Moment 2 · HTML-grunder · Genomgång", "Moment 2 · HTML · Genomgång", "metadataraden ska vara"),
        (", reviderad av [Tobias Melin]", " och [Tobias Melin]", "metadataraden ska vara"),
    ],
)
def test_metadatafel(repo, gammal, ny, fel):
    repo.ersatt(DOK, gammal, ny)
    fynd = metadata.kontrollera(repo.rot)
    assert any(fel in f for f in fynd), fynd


def test_bidrag_visas_inte_i_metadataraden(repo):
    repo.ersatt(DOK, "    roll: revision\n", "    roll: revision\n  - namn: Elev\n    roll: bidrag\n")
    assert metadata.kontrollera(repo.rot) == []


def test_saknat_metadatablock(repo):
    repo.skriv("webbutveckling-1/02-html-grunder/ny.md", "# Ny\n")
    assert "metadatablock saknas" in metadata.kontrollera(repo.rot)[0]


def test_dokument_i_kod_kontrolleras_inte(repo):
    repo.skriv("webbutveckling-1/02-html-grunder/kod/exempel/README.md", "# Exempel\n")
    repo.skriv("webbutveckling-1/02-html-grunder/kod/exempel/guide.md", "# Guide\n")
    assert metadata.kontrollera(repo.rot) == []


def test_spar_ger_moment_fran_narmaste_momentkatalog(repo):
    text = repo.las(DOK)
    repo.ta_bort(DOK)
    repo.skriv("webbutveckling-1/php/02-html-grunder/README.md", repo.las(MOMENT))
    repo.skriv("webbutveckling-1/php/02-html-grunder/html.md", text)
    assert [f for f in metadata.kontrollera(repo.rot) if "php/" in f] == []


def test_forfattare_utan_github(repo):
    repo.ersatt(DOK, "  - namn: Henrik Bygren\n    github: ByHe\n", "  - namn: Elever i årskurs 2\n")
    repo.ersatt(DOK, "[Henrik Bygren](https://github.com/ByHe)", "Elever i årskurs 2")
    assert metadata.kontrollera(repo.rot) == []


# --- K4 Läs mer --------------------------------------------------------------


def test_las_mer_utan_inledning(repo):
    repo.ersatt(DOK, "Fler filmer och länkar för momentet finns under", "Se även")
    assert "ska inledas med" in las_mer.kontrollera(repo.rot)[0]


def test_inledning_kravs_inte_utan_las_mer_i_readme(repo):
    repo.ersatt(MOMENT, "## Läs mer", "## Övrigt")
    repo.ersatt(DOK, "Fler filmer och länkar för momentet finns under", "Se även")
    assert las_mer.kontrollera(repo.rot) == []


def test_okand_grupp(repo):
    repo.ersatt(DOK, "### Filmer", "### Presentationer")
    assert "okänd grupp 'Presentationer'" in las_mer.kontrollera(repo.rot)[0]


def test_grupper_i_fel_ordning(repo):
    repo.ersatt(DOK, "### Filmer", "### Externa resurser\n\n- 🌐 [A](https://a.se) a.\n\n### Filmer")
    assert "fel ordning" in las_mer.kontrollera(repo.rot)[0]


def test_avsnitt_efter_las_mer(repo):
    repo.skriv(DOK, repo.las(DOK) + "\n## Sammanfattning\n\nText.\n")
    assert "sista avsnitt" in las_mer.kontrollera(repo.rot)[0]


def test_fotnoter_efter_las_mer_godkanns(repo):
    repo.skriv(DOK, repo.las(DOK) + "\n[^a]: En fotnot.\n    Fortsättning.\n")
    assert las_mer.kontrollera(repo.rot) == []


def test_tom_grupp(repo):
    repo.skriv(DOK, repo.las(DOK) + "\n### Dokument\n")
    fynd = las_mer.kontrollera(repo.rot)
    assert len(fynd) == 1 and "gruppen Dokument är tom" in fynd[0]


def test_tom_grupp_fore_nasta_grupp_och_fotnot(repo):
    repo.ersatt(MOMENT, "- 🎞️ [HTML](https://youtu.be/x) tar upp HTML.", "### Dokument\n\n[^a]: En fotnot.")
    fynd = las_mer.kontrollera(repo.rot)
    assert [f.split(": ", 1)[1] for f in fynd] == [
        "gruppen Filmer är tom; ta bort rubriken",
        "gruppen Dokument är tom; ta bort rubriken",
    ]


def test_lank_utan_grupp(repo):
    repo.ersatt(DOK, "### Filmer\n\n", "")
    fynd = las_mer.kontrollera(repo.rot)
    assert len(fynd) == 1 and "länken ska stå i en av grupperna" in fynd[0]


def test_bara_inledning_godkanns(repo):
    repo.ersatt(DOK, "### Filmer\n\n- 🎞️ [HTML](https://youtu.be/y) tar upp HTML.\n", "")
    assert las_mer.kontrollera(repo.rot) == []


# --- K5 Registret -------------------------------------------------------------


@pytest.mark.parametrize(
    ("gammal", "ny", "fel"),
    [
        ('"läge": "i-repot"', '"läge": "klar"', "okänt läge klar"),
        ('"läge": "i-repot"', '"läge": "kvar"', "kräver en länk till ett GitHub-ärende"),
        ('"repofil": "webbutveckling-1/README.md"', '"reprofil": "webbutveckling-1/README.md"', "okänt fält reprofil"),
        ('"repofil": "webbutveckling-1/02-html-grunder/html.md"', '"repofil": "saknas.md"', "repofilen finns inte"),
        ('"url": "https://example.com/html"', '"fil": "saknas.md"', "källans fil finns inte"),
        ('"titel": "Original", ', "", "en källa saknar titel"),
        ('"läge": "i-repot",', '"läge": "i-repot", "hänvisning": "okänd",', "hänvisningen pekar på en okänd post"),
        ('"id": "webbutveckling-1/html"', '"id": "webbutveckling-1"', "id förekommer 2 gånger"),
        ('"läge": "i-repot",', '"läge": "i-repot", "avvikelse": {"bedömning": "Liten", "tidpunkt": "2026"},', "okänd bedömning Liten"),
    ],
)
def test_registerfel(repo, gammal, ny, fel):
    repo.ersatt(REG, gammal, ny)
    fynd = register.kontrollera(repo.rot)
    assert any(fel in f for f in fynd), fynd


def test_post_utan_lage_och_hanvisning(repo):
    repo.ersatt(REG, '"läge": "i-repot",', "")
    fynd = register.kontrollera(repo.rot)
    assert len(fynd) == 1 and "webbutveckling-1/html: en post utan underposter ska ha läge eller hänvisning" in fynd[0]


def test_post_med_bara_hanvisning_godkanns(repo):
    repo.ersatt(REG, '"läge": "i-repot",', '"hänvisning": "webbutveckling-1",')
    assert register.kontrollera(repo.rot) == []


def test_tom_barnlista_raknas_som_utan_underposter(repo):
    repo.ersatt(REG, '"läge": "i-repot",', '"barn": [],')
    assert "ska ha läge eller hänvisning" in register.kontrollera(repo.rot)[0]


def test_kvar_med_arende_godkanns(repo):
    repo.ersatt(REG, '"läge": "i-repot"', '"läge": "kvar"')
    repo.ersatt(
        REG,
        '"url": "https://example.com/html"}',
        '"url": "https://example.com/html"}, {"titel": "Ärende", "url": '
        '"https://github.com/melintobias/ronnegymnasiet-infomedia/issues/1"}',
    )
    assert register.kontrollera(repo.rot) == []


def test_ogiltig_json(repo):
    repo.ersatt(REG, '"typ": "Kurs",', '"typ": "Kurs"')
    assert "ogiltig JSON" in register.kontrollera(repo.rot)[0]


def test_kursdokument_utan_post(repo):
    repo.ersatt(REG, '"repofil": "webbutveckling-1/02-html-grunder/html.md"', '"repofil": "webbutveckling-1/02-html-grunder/README.md"')
    assert "saknas i registret" in register.kontrollera(repo.rot)[0]


def test_register_som_saknas_i_sparare(repo):
    repo.skriv(".docs/framstegssparare/register/extra.json", '{"id": "extra", "titel": "Extra", "typ": "Kurs"}')
    assert "extra.json saknas i listan register" in register.kontrollera(repo.rot)[0]


def test_katalog_som_repofil(repo):
    repo.skriv("webbutveckling-1/02-html-grunder/kod/exempel/index.html", "<p>")
    repo.ersatt(REG, '"repofil": "webbutveckling-1/README.md"', '"repofil": "webbutveckling-1/02-html-grunder/kod/exempel/"')
    fynd = register.kontrollera(repo.rot)
    assert not any("repofilen finns inte" in f for f in fynd), fynd


# --- K6 Översikter --------------------------------------------------------------


def test_dokument_saknas_i_innehall(repo):
    repo.ersatt(MOMENT, "- [Introduktion till HTML](html.md) (genomgång)\n", "")
    assert "länkar inte till html.md" in oversikter.kontrollera(repo.rot)[0]


def test_moment_utan_readme(repo):
    repo.skriv("webbutveckling-1/03-css-grunder/.gitkeep", "")
    assert "webbutveckling-1/03-css-grunder/: README.md saknas" in oversikter.kontrollera(repo.rot)


def test_readme_med_metadatablock(repo):
    repo.skriv(MOMENT, "---\ntitel: x\n---\n\n" + repo.las(MOMENT))
    assert any("utan metadatablock" in f for f in oversikter.kontrollera(repo.rot))


@pytest.mark.parametrize(
    ("sokvag", "gammal", "ny"),
    [
        (MOMENT, "Moment 2 · HTML-grunder_", "Moment 2 · Moment_"),
        ("webbutveckling-1/README.md", "_Webbutveckling 1 · Planering_", "_Kurs · Planering_"),
    ],
)
def test_fel_metadatarad_i_oversikt(repo, sokvag, gammal, ny):
    repo.ersatt(sokvag, gammal, ny)
    assert "metadataraden ska vara" in oversikter.kontrollera(repo.rot)[0]


HENRIK = "[Henrik Bygren](https://github.com/ByHe)"
TOBIAS = "[Tobias Melin](https://github.com/melintobias)"


@pytest.mark.parametrize(
    ("tillagg", "godkand"),
    [
        (f" · {HENRIK}, reviderad av {TOBIAS}", True),
        (f" · {HENRIK} och Datorgruppen", True),
        (f" · {HENRIK}, {TOBIAS}", False),
        (f" · {HENRIK} · {TOBIAS}", False),
        (f" {HENRIK}", False),
        (" · ", False),
    ],
)
def test_forfattare_i_oversiktens_metadatarad(repo, tillagg, godkand):
    repo.ersatt("webbutveckling-1/README.md", "· Planering_", f"· Planering{tillagg}_")
    assert any("metadataraden ska vara" in f for f in oversikter.kontrollera(repo.rot)) is not godkand


def test_spar_kraver_readme_och_spar_i_raden(repo):
    repo.skriv("webbutveckling-1/php/03-css-grunder/README.md", "# CSS-grunder\n\n_Webbutveckling 1 · Moment 3 · CSS-grunder_\n\n## Innehåll\n")
    fynd = oversikter.kontrollera(repo.rot)
    assert "webbutveckling-1/php/: README.md saknas" in fynd
    repo.skriv("webbutveckling-1/php/README.md", "# PHP\n\n_Webbutveckling 1 · PHP_\n")
    fynd = oversikter.kontrollera(repo.rot)
    assert any("_Webbutveckling 1 · PHP · Moment 3 · CSS-grunder_" in f for f in fynd), fynd


# --- K7 Namn ------------------------------------------------------------------


def test_katalognamn_med_versaler(repo):
    repo.skriv("webbutveckling-1/02-html-grunder/Bilder/a.md", "# A\n")
    assert any("gemener och bindestreck" in f for f in namn.kontrollera(repo.rot))


def test_momentkatalog_utan_nummer(repo):
    repo.skriv("webbutveckling-1/css-grunder/README.md", "# CSS\n")
    assert any("saknar nummerprefix" in f for f in namn.kontrollera(repo.rot))


def test_dubbelt_momentnummer(repo):
    repo.skriv("webbutveckling-1/02-css-grunder/README.md", "# CSS\n")
    assert namn.kontrollera(repo.rot) == [
        "webbutveckling-1/: momentnumret 02 används flera gånger: 02-css-grunder, 02-html-grunder"
    ]


def test_samma_momentnummer_i_olika_spar_godkanns(repo):
    for spar in ("nodejs", "php"):
        repo.skriv(f"webbutveckling-1/{spar}/01-formular/README.md", "# Formulär\n")
    assert namn.kontrollera(repo.rot) == []


def test_dubbelt_momentnummer_i_spar(repo):
    for mom in ("01-formular", "01-sessioner"):
        repo.skriv(f"webbutveckling-1/php/{mom}/README.md", "# Moment\n")
    assert any("webbutveckling-1/php/: momentnumret 01" in f for f in namn.kontrollera(repo.rot))


def test_bildkatalog_utan_moment(repo):
    repo.skriv("webbutveckling-1/.img/09-okant/a.png", b"png")
    assert any("motsvarar inget moment" in f for f in namn.kontrollera(repo.rot))


def test_bild_fran_annat_moment(repo):
    repo.skriv("webbutveckling-1/03-css-grunder/README.md", "# CSS\n")
    repo.skriv("webbutveckling-1/.img/03-css-grunder/a.png", b"png")
    repo.ersatt(DOK, "## Element\n", "## Element\n\n![Bild](../.img/03-css-grunder/a.png)\n")
    assert any("bilden ska ligga i webbutveckling-1/.img/02-html-grunder/" in f for f in namn.kontrollera(repo.rot))


def test_kod_kontrolleras_inte(repo):
    repo.skriv("webbutveckling-1/02-html-grunder/kod/Projekt/src/Main.java", "class Main {}")
    assert namn.kontrollera(repo.rot) == []


# --- K8 Commits -----------------------------------------------------------------


@pytest.mark.parametrize(
    ("rubrik", "fel"),
    [
        ("docs(webutv1,html): uppdatera `html.md`", None),
        ("docs(webutv1): bearbeta kursplaneringen", None),
        ("docs(extra,git): flytta guiden", None),
        ("docs: inled Läs mer", None),
        ("fix!: rätta länken", None),
        ("Uppdatera html.md", "följer inte Conventional Commits"),
        ("feature(webutv1,html): x", "okänd typ feature"),
        ("docs(webutv3,html): x", "okänd kurs i scope: webutv3"),
        ("docs(webutv1,css): x", "okänd momentförkortning i scope: css"),
        ("docs(webutv1,html,extra): x", "scope ska vara kurs eller kurs,moment"),
    ],
)
def test_commitrubrik(repo, rubrik, fel):
    typer = commits.commit_typer(repo.rot)
    kurser = commits.tillatna_kurser(repo.rot) | {"webutv1"}
    _, moment = commits.tabeller(repo.rot)
    resultat = commits.kontrollera_rubrik(rubrik, typer, kurser, moment)
    if fel is None:
        assert resultat is None
    else:
        assert fel in resultat


def test_tabeller_och_typer_lases_fran_repot(repo):
    assert commits.commit_typer(repo.rot) == {"docs", "fix"}
    assert commits.tabeller(repo.rot) == ({"webbutveckling": "webutv"}, {"html", "git"})


def test_commits_i_intervall(repo, monkeypatch):
    monkeypatch.delenv("PRE_COMMIT_FROM_REF", raising=False)
    repo.commit("docs: första")
    bas = commits.subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=repo.rot, capture_output=True, text=True
    ).stdout.strip()
    repo.commit("docs(webutv1,html): bra")
    repo.commit("Dåligt meddelande")
    fynd = commits.kontrollera([f"{bas}..HEAD"], repo.rot)
    assert len(fynd) == 1 and "Dåligt meddelande" in fynd[0]


def test_intervall_fran_prek(repo, monkeypatch):
    repo.commit("docs: första")
    repo.commit("docs: andra")
    monkeypatch.setenv("PRE_COMMIT_FROM_REF", "HEAD~1")
    monkeypatch.setenv("PRE_COMMIT_TO_REF", "HEAD")
    assert commits.intervall([], repo.rot) == "HEAD~1..HEAD"
    # En ny gren eller en okänd commit faller tillbaka på origin/main, som saknas här.
    monkeypatch.setenv("PRE_COMMIT_FROM_REF", "0" * 40)
    assert commits.intervall([], repo.rot) is None
    monkeypatch.setenv("PRE_COMMIT_FROM_REF", "f" * 40)
    assert commits.intervall([], repo.rot) is None
