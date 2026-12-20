#!/usr/bin/env python3
"""Copy this repo into a Herdr app home: the patched Nightglass files, the layout, our keys, and ~/.local/bin/herdr-usage.

    python3 scripts/sync.py [--home DIR] [--check]

Run it on the machine whose Herdr app you want to change (WSL for the Windows app, via /mnt/c). Power Tools' mods are not
copied here: install them with Power Tools' own docs/sync-mods.py (FOR-AGENTS.md). Existing keys are never overridden.
"""
import argparse, glob, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# patches to Power Tools mods (unified diffs against its pristine files at the pinned commit): diff -> file in the home
PATCHES = {"file-editor-nvim.diff": "mods/file-editor/main.js"}

def applied(diff, target):  # `patch -R --dry-run` succeeds only when the diff is already in the file
    return subprocess.run(["patch", "-R", "-s", "--dry-run", str(target)], stdin=open(diff), capture_output=True).returncode == 0

def default_home():
    if os.environ.get("HERDR_APP_HOME"):
        return Path(os.environ["HERDR_APP_HOME"])
    for c in [Path.home() / ".config/herdr-app", *map(Path, glob.glob("/mnt/c/Users/*/.config/herdr-app"))]:
        if c.is_dir():
            return c
    sys.exit("no Herdr app home found: start the app once or pass --home")

def put(src, dst):  # whole file at once: Herdr reloads a mod when one file changes
    dst.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=dst.parent, prefix=".sync-")
    os.close(fd); shutil.copyfile(src, tmp); os.replace(tmp, dst)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("--home", type=Path, default=None)
    ap.add_argument("--check", action="store_true", help="change nothing; exit 1 when the home differs")
    a = ap.parse_args()
    home = (a.home or default_home()).expanduser()
    if not (home / "mods/nightglass").is_dir():
        sys.exit(f"{home}/mods/nightglass is missing: install Nightglass first (FOR-AGENTS.md)")
    pairs = [(f, home / f.relative_to(ROOT / "overlay")) for f in sorted((ROOT / "overlay").rglob("*")) if f.is_file()]
    pairs += [(f, home / "layouts" / f.name) for f in sorted((ROOT / "layouts").glob("*.json"))]
    stale = [d for s, d in pairs if not d.is_file() or d.read_bytes() != s.read_bytes()]
    bin_ = Path.home() / ".local/bin/herdr-usage"
    if not bin_.is_file() or bin_.read_bytes() != (ROOT / "tools/herdr-usage").read_bytes():
        stale.append(bin_)
    todo = [(ROOT / "patches" / n, home / t) for n, t in PATCHES.items() if (home / t).is_file() and not applied(ROOT / "patches" / n, home / t)]
    stale += [t for _, t in todo]
    if a.check:
        for d in stale: print("differs:", d)
        sys.exit(1 if stale else 0)
    for s, d in pairs: put(s, d)
    put(ROOT / "tools/herdr-usage", bin_); bin_.chmod(0o755)
    for diff, target in todo:
        r = subprocess.run(["patch", "-s", "--forward", str(target)], stdin=open(diff), capture_output=True, text=True)
        print(("patched " if r.returncode == 0 else "PATCH FAILED (Power Tools changed?) ") + str(target), r.stdout + r.stderr)
    kp = home / "keys.json"
    ours, mine = json.loads((ROOT / "keys.json").read_text()), json.loads(kp.read_text())
    added = []
    for sec, binds in ours.items():
        for k, v in binds.items():
            cur = mine.setdefault(sec, {}).get(k)
            if cur is None: mine[sec][k] = v; added.append(k)
            elif cur != v: print(f"keys: {k} is already {cur}; kept")
    if added:
        shutil.copyfile(kp, kp.with_name("keys.json.bak-herdr-app")); kp.write_text(json.dumps(mine, indent=2) + "\n")
    print(f"synced {len(pairs)} files into {home}; keys added: {added or 'none'}; herdr-usage installed")

if __name__ == "__main__":
    main()
