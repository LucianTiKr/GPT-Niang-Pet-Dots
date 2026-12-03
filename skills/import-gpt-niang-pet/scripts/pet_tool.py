#!/usr/bin/env python3
"""Verify the frozen atlas, build a desktop install link, or install locally."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import json
import os
import re
import shutil
import struct
import tempfile
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import urlopen

SHA256 = "b2f58cf114b97e8346f04a71a39f21a83f63b5af72ebc1cc088cb6143efc9b83"
PET_ID = "gpt-niang-elegant"
NAME = "GPT 娘"
DESCRIPTION = "白发紫瞳的大头柔线 Q 版小龙娘"

ROOT = Path(__file__).resolve().parents[3]
ASSET = ROOT / "assets" / "gpt-niang-v2.png"
ASSET_URL_PATH = "assets/gpt-niang-v2.png"
MAX_BYTES = 20 * 1024 * 1024

def verify_bytes(content):
    if sha256(content).hexdigest() != SHA256:
        raise SystemExit("SHA-256 mismatch: not the exact approved v2 PNG. Nothing changed.")
    if content[:8] != b"\x89PNG\r\n\x1a\n" or struct.unpack(">II",content[16:24]) != (1536,2288):
        raise SystemExit("Unexpected PNG dimensions or format. Nothing changed.")
    return content

def verify(path):
    return verify_bytes(Path(path).read_bytes())

def github_raw(repo, ref="HEAD"):
    u = urlsplit(repo)
    chunks = u.path.strip("/").split("/")
    if u.scheme != "https" or u.netloc.lower() != "github.com" or u.query or u.fragment or len(chunks) != 2:
        raise SystemExit("Expected https://github.com/OWNER/REPO")
    owner, project = chunks
    project = project.removesuffix(".git")
    if not all(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", a) for a in (owner, project, ref)):
        raise SystemExit("Use a simple GitHub owner, repo and HEAD, tag or commit name.")
    return f"https://raw.githubusercontent.com/{owner}/{project}/{quote(ref)}/{ASSET_URL_PATH}"

def fetch(repo, ref, output):
    url = github_raw(repo, ref)
    with urlopen(url, timeout=30) as response:
        final = urlsplit(response.geturl())
        if final.scheme != "https" or final.netloc.lower() != "raw.githubusercontent.com":
            raise SystemExit("Unexpected GitHub download destination.")
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise SystemExit("Asset larger than the supported limit.")
    verify_bytes(data)
    dest = Path(output)
    with dest.open("xb") as f:
        f.write(data)
    return dest

def link(url):
    u = urlsplit(url)
    if u.scheme != "https" or not u.hostname or u.username or u.password or u.fragment:
        raise SystemExit("Supply a direct HTTPS asset URL without user info or a fragment.")
    return "codex://pets/install?" + urlencode(dict(
        name=NAME, description=DESCRIPTION, imageUrl=url, spriteVersionNumber=2
    ))

def local(path, home):
    data = verify(path)
    codex_home = Path(home or os.environ.get("CODEX_HOME") or Path.home()/".codex").expanduser()
    parent = codex_home / "pets"
    parent.mkdir(parents=True, exist_ok=True)
    dest = parent / PET_ID
    manifest = dict(id=PET_ID, displayName=NAME, description=DESCRIPTION,
                    spritesheetPath="spritesheet.png", spriteVersionNumber=2)
    if dest.exists() or dest.is_symlink():
        asset, meta = dest/"spritesheet.png", dest/"pet.json"
        if not dest.is_symlink() and asset.is_file() and meta.is_file() and \
           asset.read_bytes()==data and json.loads(meta.read_text(encoding="utf-8"))==manifest:
            print(f"Already installed: {dest}")
            return
        raise SystemExit(f"Existing pet folder differs; no files overwritten: {dest}")
    stage = Path(tempfile.mkdtemp(prefix=".gpt-niang-", dir=parent))
    try:
        (stage/"spritesheet.png").write_bytes(data)
        (stage/"pet.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        if dest.exists() or dest.is_symlink():
            raise SystemExit(f"Folder appeared during import; not overwritten: {dest}")
        stage.rename(dest)
    finally:
        if stage.exists():
            shutil.rmtree(stage)
    print(f"Installed: {dest}. Refresh Settings > Pets and select GPT 娘.")

def main():
    p = ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("verify").add_argument("file")
    sub.add_parser("link").add_argument("url")
    install = sub.add_parser("local")
    install.add_argument("file")
    install.add_argument("--codex-home", help="Override Codex home; useful for a dry test location.")
    install_ready = sub.add_parser("install", help="Install the exact PNG bundled in this repo.")
    install_ready.add_argument("--codex-home")
    for name in ("github-link", "fetch"):
        parser = sub.add_parser(name)
        parser.add_argument("repo")
        parser.add_argument("--ref", default="HEAD", help="Prefer a version tag or commit.")
        if name == "fetch":
            parser.add_argument("output")
    args = p.parse_args()
    if args.command == "verify":
        verify(args.file)
        print("Verified exact approved GPT 娘 v2 PNG: 1536x2288; SHA-256 " + SHA256)
    elif args.command == "link":
        print(link(args.url))
    elif args.command == "github-link":
        print(link(github_raw(args.repo,args.ref)))
    elif args.command == "fetch":
        print(fetch(args.repo,args.ref,args.output))
    else:
        local(ASSET if args.command == "install" else args.file,args.codex_home)

if __name__ == "__main__":
    main()
