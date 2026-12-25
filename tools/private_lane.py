#!/usr/bin/env python3
"""Lay out a home's private lane (PRIVATE-LANE.md) beside its public calendar. On this machine only.

  python3 -I tools/private_lane.py <org> [--page URL] [--calendar DIR] [--dest DIR]

It reads the home's name, zone and id_domain from the public calendar's calendar.toml (default ~/<org>/calendar), and
writes ~/<org>/calendar-private: a git repository with the hooks, and nothing on GitHub. --page is the community's own
public page about its meetings, where an event with no more_url points. scripts/create-on-github.sh --private <org>
creates it on GitHub, private: a person runs that, a helper never does.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tomllib

TEMPLATE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("org")
    ap.add_argument("--page")
    ap.add_argument("--calendar")
    ap.add_argument("--dest")
    a = ap.parse_args(argv)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}", a.org):
        raise SystemExit(f"{a.org!r} is not a GitHub organisation name")
    skeleton = os.path.join(TEMPLATE, "private-lane")
    if not os.path.isdir(skeleton):
        raise SystemExit("run this from calendar-template: a home's own calendar does not hold the skeleton")
    public = os.path.abspath(a.calendar or os.path.expanduser(f"~/{a.org}/calendar"))
    with open(os.path.join(public, "calendar.toml"), "rb") as fh:
        c = tomllib.load(fh)["calendar"]
    dest = os.path.abspath(a.dest or os.path.expanduser(f"~/{a.org}/calendar-private"))
    if os.path.exists(dest) and os.listdir(dest):
        raise SystemExit(f"{dest} already has files: a private lane is laid only into an empty folder")
    shutil.copytree(skeleton, dest, dirs_exist_ok=True)
    os.makedirs(os.path.join(dest, "tools"))
    shutil.copy2(os.path.join(TEMPLATE, "tools", "calgen.py"), os.path.join(dest, "tools"))
    os.makedirs(os.path.join(dest, "scripts"))
    shutil.copy2(os.path.join(TEMPLATE, "scripts", "install-hooks.sh"), os.path.join(dest, "scripts"))
    shutil.copy2(os.path.join(TEMPLATE, "PRIVATE-LANE.md"), dest)
    for f in sorted(os.listdir(os.path.join(TEMPLATE, ".githooks"))):
        shutil.copy2(os.path.join(TEMPLATE, ".githooks", f), os.path.join(dest, ".githooks", f))
    os.chmod(os.path.join(dest, ".githooks", "pre-push"), 0o755)
    words = {"name": f"{c['name']}: private", "home": c["home"], "org": a.org.lower(), "page": a.page or c["base_url"],
             "timezone": c["default_timezone"], "id_domain": c["id_domain"]}
    for rel in ("calendar.toml", "README.md"):
        p = os.path.join(dest, rel)
        with open(p, encoding="utf-8") as fh:
            text = fh.read()
        for k, v in words.items():
            text = text.replace("{{" + k + "}}", v.replace("\\", "\\\\").replace('"', '\\"') if rel.endswith(".toml") else v)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(text)
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=dest, check=True)
    subprocess.run(["sh", "scripts/install-hooks.sh"], cwd=dest, check=True, stdout=subprocess.DEVNULL)
    print(f"laid out {dest}, on this machine only\n  next: add events, then  python3 -I tools/calgen.py check"
          f"  and  python3 -I tools/calgen.py guard --public {os.path.relpath(public, dest)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
