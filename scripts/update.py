#!/usr/bin/env python3
"""Met à jour Casks/t2decode.rb depuis la dernière release signée de T2DECODE.

La somme du DMG n'est acceptée que si SHA256SUMS.txt porte une signature
Sigstore valide émise par release.yml de TUTODECODE-FR/T2DECODE pour
l'étiquette exacte de la release, et si la version n'est pas plus ancienne
que celle du cask. Sinon le script échoue et le cask ne change pas.
"""
import json
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

REPO = "TUTODECODE-FR/T2DECODE"
ASSET = "T2DECODE-macOS.dmg"
CASK = Path(__file__).resolve().parent.parent / "Casks" / "t2decode.rb"
ISSUER = "https://token.actions.githubusercontent.com"


def get(url, limit=1 << 20):
    req = urllib.request.Request(url, headers={"User-Agent": "homebrew-tap-update"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read(limit + 1)
    if len(data) > limit:
        sys.exit(f"réponse trop volumineuse : {url}")
    return data


def main():
    rel = json.loads(get(f"https://api.github.com/repos/{REPO}/releases/latest"))
    tag = rel["tag_name"]
    if not re.fullmatch(r"v\d+\.\d+\.\d+", tag):
        sys.exit(f"étiquette inattendue : {tag}")
    version = tag[1:]
    cask = CASK.read_text(encoding="utf-8")
    m = re.search(r'^  version "(\d+\.\d+\.\d+)"$', cask, re.M)
    if not m:
        sys.exit("version introuvable dans le cask")
    current = tuple(int(x) for x in m.group(1).split("."))
    new = tuple(int(x) for x in version.split("."))
    if new == current:
        print(f"déjà à jour ({version})")
        return
    if new < current:
        sys.exit(f"version {version} plus ancienne que {m.group(1)}")

    base = f"https://github.com/{REPO}/releases/download/{tag}"
    with tempfile.TemporaryDirectory() as d:
        sums, bundle = Path(d, "SHA256SUMS.txt"), Path(d, "SHA256SUMS.txt.sigstore.json")
        sums.write_bytes(get(f"{base}/SHA256SUMS.txt"))
        bundle.write_bytes(get(f"{base}/SHA256SUMS.txt.sigstore.json"))
        subprocess.run(["cosign", "verify-blob", "--bundle", str(bundle),
                        "--certificate-oidc-issuer", ISSUER,
                        "--certificate-identity",
                        f"https://github.com/{REPO}/.github/workflows/release.yml@refs/tags/{tag}",
                        str(sums)],
                       check=True)
        lines = sums.read_text(encoding="utf-8").splitlines()

    hashes = [ln.split()[0] for ln in lines
              if len(ln.split()) == 2 and ln.split()[1].lstrip("*") == ASSET]
    if len(hashes) != 1 or not re.fullmatch(r"[0-9a-f]{64}", hashes[0]):
        sys.exit(f"{ASSET} absent ou ambigu dans SHA256SUMS.txt")

    cask, n1 = re.subn(r'^  version "[^"]+"$', f'  version "{version}"', cask, count=1, flags=re.M)
    cask, n2 = re.subn(r'^  sha256 "[0-9a-f]{64}"$', f'  sha256 "{hashes[0]}"', cask, count=1, flags=re.M)
    if n1 != 1 or n2 != 1:
        sys.exit("cask : version ou sha256 non remplacé")
    CASK.write_text(cask, encoding="utf-8")
    print(f"t2decode {version} ({hashes[0]})")


main()
