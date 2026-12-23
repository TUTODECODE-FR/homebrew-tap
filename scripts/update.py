#!/usr/bin/env python3
"""Met à jour les casks depuis les releases GitHub des applications TUTODECODE.

Pour chaque application, la somme de l'archive macOS vient de SHA256SUMS.txt
de la release. Si l'application signe ce fichier avec Sigstore (sigstore=True),
la somme n'est acceptée qu'avec une signature valide émise par release.yml du
dépôt pour l'étiquette exacte. Une version plus ancienne que celle du cask est
refusée. Un cask absent est créé depuis son modèle à la première release
signée. Une application en échec ne bloque pas les autres, mais le script
se termine en erreur.
"""
import json
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

CASKS = Path(__file__).resolve().parent.parent / "Casks"
ISSUER = "https://token.actions.githubusercontent.com"

APPS = [
    {
        "cask": "t2decode",
        "repo": "TUTODECODE-FR/T2DECODE",
        "asset": "T2DECODE-macOS.dmg",
        "tag": r"v\d+\.\d+\.\d+",
        "sigstore": True,
        "prerelease": False,
    },
    {
        "cask": "tdc-studio",
        "repo": "TUTODECODE-FR/tdc-sdk",
        "asset": "TDC-Studio-macOS.dmg",
        "tag": r"v\d+\.\d+\.\d+(\.\d+)?",
        "sigstore": True,
        "prerelease": False,
        "modele": '''cask "tdc-studio" do
  version "0"
  sha256 "{sha}"

  url "https://github.com/TUTODECODE-FR/tdc-sdk/releases/download/v#{{version}}/TDC-Studio-macOS.dmg"
  name "TDC Studio"
  desc "Editor for courses in the TUTODECODE Script (.tdc) format"
  homepage "https://tutodecode.org/projets/tdc-studio/"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on macos: ">= :catalina"

  app "TDC Studio.app"

  zap trash: [
    "~/Library/Application Support/org.tutodecode.tdc.studio",
    "~/Library/Caches/org.tutodecode.tdc.studio",
    "~/Library/Preferences/org.tutodecode.tdc.studio.plist",
    "~/Library/Saved Application State/org.tutodecode.tdc.studio.savedState",
  ]
end
''',
    },
    {
        # Pas encore de signature Sigstore : somme lue sur GitHub (HTTPS),
        # application signée Developer ID et notarisée par Apple.
        "cask": "t2c-phantom",
        "repo": "TUTODECODE-FR/T2C-Phantom",
        "asset": "T2C-Phantom-macOS-universal.zip",
        "tag": r"v\d+\.\d+\.\d+",
        "sigstore": False,
        "prerelease": True,
    },
]


def get(url, limit=1 << 20):
    req = urllib.request.Request(url, headers={"User-Agent": "homebrew-tap-update"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read(limit + 1)
    if len(data) > limit:
        raise RuntimeError(f"réponse trop volumineuse : {url}")
    return data


class SansSignature(Exception):
    """Release sans SHA256SUMS.txt.sigstore.json."""


def last_tag(app):
    rels = json.loads(get(f"https://api.github.com/repos/{app['repo']}/releases?per_page=30"))
    for rel in rels:
        if rel["draft"] or (rel["prerelease"] and not app["prerelease"]):
            continue
        if re.fullmatch(app["tag"], rel["tag_name"]):
            return rel["tag_name"]
    raise RuntimeError("aucune release publiée")


def asset_hash(app, tag):
    base = f"https://github.com/{app['repo']}/releases/download/{tag}"
    with tempfile.TemporaryDirectory() as d:
        sums = Path(d, "SHA256SUMS.txt")
        sums.write_bytes(get(f"{base}/SHA256SUMS.txt"))
        if app["sigstore"]:
            bundle = Path(d, "SHA256SUMS.txt.sigstore.json")
            try:
                bundle.write_bytes(get(f"{base}/SHA256SUMS.txt.sigstore.json"))
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    raise SansSignature(tag) from e
                raise
            subprocess.run(["cosign", "verify-blob", "--bundle", str(bundle),
                            "--certificate-oidc-issuer", ISSUER,
                            "--certificate-identity",
                            f"https://github.com/{app['repo']}/.github/workflows/release.yml@refs/tags/{tag}",
                            str(sums)],
                           check=True)
        lines = sums.read_text(encoding="utf-8").splitlines()
    hashes = [ln.split()[0] for ln in lines
              if len(ln.split()) == 2 and ln.split()[1].lstrip("*") == app["asset"]]
    if len(hashes) != 1 or not re.fullmatch(r"[0-9a-f]{64}", hashes[0]):
        raise RuntimeError(f"{app['asset']} absent ou ambigu dans SHA256SUMS.txt")
    return hashes[0]


def update(app):
    path = CASKS / f"{app['cask']}.rb"
    tag = last_tag(app)
    version = tag[1:]
    cask = path.read_text(encoding="utf-8") if path.exists() else app["modele"].format(sha="0" * 64)
    m = re.search(r'^  version "([\d.]+)"$', cask, re.M)
    if not m:
        raise RuntimeError("version introuvable dans le cask")
    current = tuple(int(x) for x in m.group(1).split("."))
    new = tuple(int(x) for x in version.split("."))
    if new == current:
        print(f"{app['cask']} : déjà à jour ({version})")
        return
    if new < current:
        raise RuntimeError(f"version {version} plus ancienne que {m.group(1)}")
    try:
        sha = asset_hash(app, tag)
    except SansSignature:
        if path.exists():
            raise RuntimeError(f"{tag} : SHA256SUMS.txt n'est pas signé") from None
        # Nouveau cask : créé à la première release signée
        print(f"{app['cask']} : {tag} non signée, cask créé à la prochaine release signée")
        return
    cask, n1 = re.subn(r'^  version "[^"]+"$', f'  version "{version}"', cask, count=1, flags=re.M)
    cask, n2 = re.subn(r'^  sha256 "[0-9a-f]{64}"$', f'  sha256 "{sha}"', cask, count=1, flags=re.M)
    if n1 != 1 or n2 != 1:
        raise RuntimeError("version ou sha256 non remplacé")
    path.write_text(cask, encoding="utf-8")
    print(f"{app['cask']} {version} ({sha})")


def main():
    echecs = []
    for app in APPS:
        try:
            update(app)
        except Exception as e:  # noqa: BLE001 : signalé, puis échec global
            print(f"::error::{app['cask']} : {e}")
            echecs.append(app["cask"])
    if echecs:
        sys.exit(f"échec : {', '.join(echecs)}")


main()
