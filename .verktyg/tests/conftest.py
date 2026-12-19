"""Hjälpfunktioner som bygger små Git-repon för testerna."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

import pytest


def pytest_configure(config: pytest.Config) -> None:
    """Git sätter `GIT_DIR` med flera variabler när en krok körs. Då skulle
    Git i testerna arbeta mot det riktiga repot i stället för testrepot."""
    for namn in [n for n in os.environ if n.startswith("GIT_")]:
        del os.environ[namn]

CONTRIBUTING = """# Bidra

## Commits

| Kurs                    | Förkortning |
|-------------------------|-------------|
| Webbutveckling          | `webutv`    |

| Moment | Förkortning |
|--------|-------------|
| `html-grunder` | `html` |
| `git` | `git` |

## Kontroller före push
"""

KONVENTIONER = """convention:
  commitTypes:
    - docs
    - fix
  commitScopes: []
changelog:
  commitTypes:
    - feat
"""

KURS_README = "# Webbutveckling 1\n\n_Webbutveckling 1 · Planering_\n"
MOMENT_README = """# HTML-grunder

_Webbutveckling 1 · Moment 2 · HTML-grunder_

## Innehåll

- [Introduktion till HTML](html.md) (genomgång)

## Läs mer

### Filmer

- 🎞️ [HTML](https://youtu.be/x) tar upp HTML.
"""
DOKUMENT = """---
titel: Introduktion till HTML
kurs: webbutveckling-1
moment: 02-html-grunder
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [html, semantik]
licens: CC-BY-NC-SA-4.0
---

# Introduktion till HTML

_Webbutveckling 1 · Moment 2 · HTML-grunder · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Element

Se [rubriken](#element) och 📖 [MDN](https://developer.mozilla.org/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Filmer

- 🎞️ [HTML](https://youtu.be/y) tar upp HTML.
"""
REGISTER = """{
  "id": "webbutveckling-1",
  "titel": "Webbutveckling 1",
  "typ": "Kurs",
  "repofil": "webbutveckling-1/README.md",
  "barn": [
    {
      "id": "webbutveckling-1/html",
      "titel": "Introduktion till HTML",
      "typ": "Genomgång",
      "läge": "i-repot",
      "repofil": "webbutveckling-1/02-html-grunder/html.md",
      "källor": [{"titel": "Original", "url": "https://example.com/html"}]
    }
  ]
}
"""
SPARARE = "const register = [\n  'webbutveckling-1',\n];\n"


def git(rot: Path, *argument: str) -> str:
    return subprocess.run(
        ["git", *argument], cwd=rot, check=True, capture_output=True, text=True, encoding="utf-8"
    ).stdout


class Repo:
    """Ett Git-repo med ett minimalt kursmaterial som testerna ändrar i."""

    def __init__(self, rot: Path):
        self.rot = rot

    @classmethod
    def skapa(cls, rot: Path) -> Repo:
        repo = cls(rot)
        repo._fyll()
        return repo

    def _fyll(self) -> None:
        rot = self.rot
        git(rot, "init", "-q", "-b", "main")
        git(rot, "config", "user.name", "Test")
        git(rot, "config", "user.email", "test@example.com")
        git(rot, "config", "commit.gpgsign", "false")
        self.skriv("CONTRIBUTING.md", CONTRIBUTING)
        self.skriv("git-conventional-commits.yaml", KONVENTIONER)
        self.skriv("webbutveckling-1/README.md", KURS_README)
        self.skriv("webbutveckling-1/02-html-grunder/README.md", MOMENT_README)
        self.skriv("webbutveckling-1/02-html-grunder/html.md", DOKUMENT)
        self.skriv(".docs/framstegssparare/register/webbutveckling-1.json", REGISTER)
        self.skriv(".docs/framstegssparare/sparare.js", SPARARE)

    def skriv(self, sokvag: str, innehall: str | bytes) -> None:
        fil = self.rot / sokvag
        fil.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(innehall, bytes):
            fil.write_bytes(innehall)
        else:
            fil.write_text(innehall, encoding="utf-8", newline="\n")
        git(self.rot, "add", sokvag)

    def las(self, sokvag: str) -> str:
        return (self.rot / sokvag).read_text(encoding="utf-8")

    def ersatt(self, sokvag: str, gammal: str, ny: str) -> None:
        text = self.las(sokvag)
        assert gammal in text, gammal
        self.skriv(sokvag, text.replace(gammal, ny, 1))

    def ta_bort(self, sokvag: str) -> None:
        git(self.rot, "rm", "-qf", sokvag)

    def commit(self, meddelande: str) -> None:
        git(self.rot, "commit", "-q", "--allow-empty", "--no-verify", "-m", meddelande)


@pytest.fixture(scope="session")
def mall(tmp_path_factory: pytest.TempPathFactory) -> Path:
    return Repo.skapa(tmp_path_factory.mktemp("mall")).rot


@pytest.fixture
def repo(mall: Path, tmp_path: Path) -> Repo:
    rot = tmp_path / "repo"
    shutil.copytree(mall, rot)
    return Repo(rot)
