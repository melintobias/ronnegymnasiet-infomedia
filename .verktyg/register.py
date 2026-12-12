"""Kontrollerar registret enligt `Framstegsspårare` i CONTRIBUTING.md.

Användning från repots rot:

    python .verktyg/register.py

Kontrollerar att varje JSON-fil i registret går att tolka och listas i
`sparare.js`, att posterna bara har kända fält med tillåtna värden, att `id`
är unika, att poster utan underposter har `läge` eller `hänvisning`, att
`hänvisning` pekar på en befintlig post, att repofiler finns och
att varje kursdokument har en post.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from gemensamt import ROOT, ar_kursdokument, rapportera, sparade_filer, sparade_kataloger

REGISTER = ".docs/framstegssparare/register"
SPARARE = ".docs/framstegssparare/sparare.js"
FALT = {"id", "titel", "typ", "läge", "repofil", "källor", "barn", "hänvisning", "anteckning", "avvikelse"}
LAGEN = {"i-repot", "länkad", "okontrollerat", "kvar", "externt", "utgår"}
BEDOMNINGAR = {"Allvarlig", "Övrig", "Bedömning återstår"}
ARENDE = re.compile(r"^https://github\.com/melintobias/ronnegymnasiet-infomedia/issues/\d+$")


def kontrollera(rot: Path = ROOT) -> list[str]:
    filer = sparade_filer(rot)
    filmangd = set(filer)
    kataloger = sparade_kataloger(filer)

    def finns(sokvag: str) -> bool:
        sokvag = sokvag.split("#")[0]
        return sokvag in filmangd or sokvag.rstrip("/") in kataloger

    registerfiler = [f for f in filer if f.startswith(REGISTER + "/") and f.endswith(".json")]
    fynd: list[str] = []

    listade = re.search(r"const register = \[(.*?)\];", (rot / SPARARE).read_text(encoding="utf-8"), re.S)
    listade_namn = set(re.findall(r"'([^']+)'", listade.group(1))) if listade else set()
    namn = {Path(f).stem for f in registerfiler}
    for saknas in sorted(namn - listade_namn):
        fynd.append(f"{SPARARE}: registret {saknas}.json saknas i listan register")
    for saknas in sorted(listade_namn - namn):
        fynd.append(f"{SPARARE}: {saknas}.json finns inte i {REGISTER}/")

    poster: list[tuple[str, dict]] = []

    def samla(fil: str, post: object, stig: str) -> None:
        if not isinstance(post, dict):
            fynd.append(f"{fil}: {stig} är inte ett objekt")
            return
        poster.append((fil, post))
        barnposter = post.get("barn", [])
        for i, barn in enumerate(barnposter if isinstance(barnposter, list) else []):
            samla(fil, barn, f"{post.get('id', stig)} › barn[{i}]")

    for fil in registerfiler:
        try:
            data = json.loads((rot / fil).read_text(encoding="utf-8"))
        except json.JSONDecodeError as fel:
            fynd.append(f"{fil}:{fel.lineno}: ogiltig JSON: {fel.msg}")
            continue
        samla(fil, data, "roten")

    antal: dict[str, int] = {}
    for _, post in poster:
        if isinstance(post.get("id"), str):
            antal[post["id"]] = antal.get(post["id"], 0) + 1
    repofiler = set()

    for fil, post in poster:
        pid = post.get("id")
        plats = f"{fil}: {pid}"
        for nyckel in sorted(set(post) - FALT):
            fynd.append(f"{plats}: okänt fält {nyckel}")
        for nyckel in ("id", "titel", "typ"):
            if not isinstance(post.get(nyckel), str) or not post[nyckel].strip():
                fynd.append(f"{plats}: fältet {nyckel} saknas eller är tomt")
        if isinstance(pid, str) and antal[pid] > 1:
            fynd.append(f"{plats}: id förekommer {antal[pid]} gånger")
        lage = post.get("läge")
        if lage is not None and lage not in LAGEN:
            fynd.append(f"{plats}: okänt läge {lage}")
        if not post.get("barn") and not lage and not post.get("hänvisning"):
            fynd.append(f"{plats}: en post utan underposter ska ha läge eller hänvisning")
        if lage == "i-repot" and "repofil" not in post:
            fynd.append(f"{plats}: läget i-repot kräver repofil")
        if "repofil" in post:
            repofiler.add(post["repofil"])
            if not finns(post["repofil"]):
                fynd.append(f"{plats}: repofilen finns inte: {post['repofil']}")
        if "hänvisning" in post and post["hänvisning"] not in antal:
            fynd.append(f"{plats}: hänvisningen pekar på en okänd post: {post['hänvisning']}")
        if "barn" in post and not isinstance(post["barn"], list):
            fynd.append(f"{plats}: barn är ingen lista")

        kallor = post.get("källor", [])
        if not isinstance(kallor, list):
            fynd.append(f"{plats}: källor är ingen lista")
            kallor = []
        for kalla in kallor:
            if not isinstance(kalla, dict) or not kalla.get("titel"):
                fynd.append(f"{plats}: en källa saknar titel")
                continue
            okanda = set(kalla) - {"titel", "fil", "url"}
            if okanda:
                fynd.append(f"{plats}: okänt fält i källa: {', '.join(sorted(okanda))}")
            if ("fil" in kalla) == ("url" in kalla):
                fynd.append(f"{plats}: källan {kalla['titel']} ska ha antingen fil eller url")
            elif "fil" in kalla and not finns(kalla["fil"]):
                fynd.append(f"{plats}: källans fil finns inte: {kalla['fil']}")
            elif "url" in kalla and not str(kalla["url"]).startswith(("https://", "http://")):
                fynd.append(f"{plats}: källans url är inte en webbadress: {kalla['url']}")

        if lage in {"kvar", "okontrollerat"} and not any(
            ARENDE.match(str(k.get("url", ""))) for k in kallor if isinstance(k, dict)
        ):
            fynd.append(f"{plats}: läget {lage} kräver en länk till ett GitHub-ärende i källor")
        if lage == "utgår" and (not post.get("anteckning") or not kallor):
            fynd.append(f"{plats}: läget utgår kräver anteckning och källor")
        if lage == "externt" and not kallor:
            fynd.append(f"{plats}: läget externt kräver källrepot i källor")

        avvikelse = post.get("avvikelse")
        if avvikelse is not None:
            if not isinstance(avvikelse, dict) or set(avvikelse) != {"bedömning", "tidpunkt"}:
                fynd.append(f"{plats}: avvikelse ska ha exakt fälten bedömning och tidpunkt")
            else:
                if avvikelse["bedömning"] not in BEDOMNINGAR:
                    fynd.append(f"{plats}: okänd bedömning {avvikelse['bedömning']}")
                if not isinstance(avvikelse["tidpunkt"], str) or not avvikelse["tidpunkt"].strip():
                    fynd.append(f"{plats}: avvikelsens tidpunkt saknas")

    for dokument in filer:
        if ar_kursdokument(dokument) and dokument not in repofiler:
            fynd.append(f"{dokument}: kursdokumentet saknas i registret (repofil)")
    return fynd


def main() -> int:
    return rapportera(kontrollera())


if __name__ == "__main__":
    sys.exit(main())
