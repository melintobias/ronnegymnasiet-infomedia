"""Testar att prek har samma version i dokumentationen som i CI."""

from __future__ import annotations

import re

from gemensamt import ROOT

# Avinstallation sker med den version som installerade krokarna.
PREK = re.compile(r"uvx prek(?:@([\d.]+\d))?(?![\w.@-]| uninstall)")


def test_prek_ar_last_till_samma_version():
    versioner = {
        fil: set(PREK.findall((ROOT / fil).read_text(encoding="utf-8")))
        for fil in ("CONTRIBUTING.md", ".github/workflows/ci.yaml")
    }
    ci = versioner[".github/workflows/ci.yaml"]
    assert len(ci) == 1 and "" not in ci, versioner
    assert versioner["CONTRIBUTING.md"] == ci
