#!/usr/bin/env python3
"""Materialize the pinned Tree-sitter sources and check or update editor queries."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile
import tomllib

ROOT = Path(__file__).resolve().parent
REPOSITORY = "https://github.com/hirsel-lang/hirsel"
PATH = "editors/tree-sitter-hirsel"


def revision():
    with (ROOT / "zed/extension.toml").open("rb") as manifest:
        grammars = tomllib.load(manifest)["grammars"]
    rev = grammars["hirsel"]["rev"]
    if not re.fullmatch("[0-9a-f]{40}", rev) or grammars != {
        name: dict(repository=REPOSITORY, rev=rev, path=path)
        for name, path in (("hirsel", PATH), ("hirsel_data", PATH + "/data"))
    }:
        raise SystemExit("Pin both Zed grammars to the same full Hirsel commit and canonical paths")
    return rev


def materialize(output):
    rev = revision()
    cache = ROOT / ".grammar.git"
    git = ["git", "-C", str(cache)]
    if not cache.exists():
        subprocess.run(["git", "init", "--quiet", "--bare", cache], check=True)
        subprocess.run([*git, "remote", "add", "origin", REPOSITORY], check=True)
    if subprocess.run([*git, "cat-file", "-e", rev], stderr=subprocess.DEVNULL).returncode:
        subprocess.run([*git, "fetch", "--quiet", "--depth=1", "--no-tags",
                        "--filter=blob:none", "origin", rev], check=True)
    output.mkdir(parents=True, exist_ok=True)
    subprocess.run([*git, "--work-tree", output.resolve(), "restore", "--source", f"{rev}:{PATH}",
                    "--worktree", "--", "src", "data/src", "tree-sitter.json", "queries", "data/queries"],
                   check=True)


def queries(grammar, stage):
    def sync(source, target):
        path = ROOT / target
        if stage:
            path.write_bytes(source.read_bytes())
        elif path.read_bytes() != source.read_bytes():
            raise SystemExit(f"Stale {target}. Run python3 grammar.py --stage")

    for name in ("highlights.scm", "injections.scm", "locals.scm"):
        sync(grammar / "queries" / name, f"nvim/queries/hirsel/{name}")
    data = grammar / "data/queries/hirsel_data/highlights.scm"
    sync(data, "nvim/queries/hirsel_data/highlights.scm")
    sync(data, "zed/languages/hirsel-data/highlights.scm")
    sync(grammar / "queries/highlights.scm", "zed/languages/hirsel/highlights.scm")
    injections = grammar / "queries/injections.scm"
    target = ROOT / "zed/languages/hirsel/injections.scm"
    if any(line.partition(";")[0].strip() for line in injections.read_text().splitlines()):
        sync(injections, target)
    elif stage:
        target.unlink(missing_ok=True)
    elif target.exists():
        raise SystemExit("Zed must omit the empty Hirsel injections query")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", action="store_true", help="update checked-in queries instead of checking")
    parser.add_argument("--output", type=Path, help="retain the grammar in this build directory")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as scratch:
        grammar = args.output or Path(scratch)
        materialize(grammar)
        queries(grammar, args.stage)
