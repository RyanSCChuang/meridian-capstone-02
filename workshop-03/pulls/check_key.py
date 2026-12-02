"""Check that the Census API key has not leaked into anything Git would commit.

Loads CENSUS_API_KEY from the repo-root .env the same way
census_counties.py does, then searches for that exact value in:

  1. every file Git would commit now: tracked files plus untracked files
     that .gitignore does not exclude (the working-tree copies);
  2. the full Git history: the file contents of every commit reachable
     from any ref (branches, tags, stash), and every commit message.

Prints file names and commit IDs only, never the key. The key is passed to
git on stdin, not on the command line, so it does not show up in the
process list either.
"""

import os
import subprocess
import sys
from pathlib import Path

from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parents[2]


def git(*args: str, stdin: bytes | None = None) -> bytes:
    return subprocess.run(
        ["git", *args], cwd=REPO_ROOT, input=stdin, capture_output=True, check=False
    ).stdout


def main() -> None:
    load_dotenv(REPO_ROOT / ".env")
    key = os.environ.get("CENSUS_API_KEY")
    if not key:
        sys.exit("CENSUS_API_KEY is not set in .env. Nothing was checked.")
    needle = key.encode()

    # 1. Files Git would commit: tracked + untracked-but-not-ignored.
    paths = [
        p.decode()
        for p in git("ls-files", "-z", "--cached", "--others", "--exclude-standard").split(b"\0")
        if p
    ]
    hits_now = []
    for p in paths:
        f = REPO_ROOT / p
        if f.is_file():
            try:
                if needle in f.read_bytes():
                    hits_now.append(p)
            except OSError:
                pass
    print(f"Files Git would commit: {len(paths)} checked, {len(hits_now)} contain the key.")
    for p in hits_now:
        print(f"  {p}")

    # 2. Full history: file contents of every commit, and commit messages.
    commits = git("rev-list", "--all").decode().split()
    hits_hist = []
    for c in commits:
        out = git("grep", "-a", "-l", "-F", "-f", "-", c, stdin=needle + b"\n")
        for line in out.decode(errors="replace").splitlines():
            hits_hist.append(line)  # "<commit>:<path>"
        if needle in git("log", "-1", "--format=%B", c):
            hits_hist.append(f"{c}: (commit message)")
    print(f"Git history: {len(commits)} commits checked, {len(hits_hist)} hits.")
    for h in hits_hist:
        print(f"  {h}")

    if hits_now or hits_hist:
        sys.exit(1)
    print("Key not found anywhere Git would commit or has committed.")


if __name__ == "__main__":
    main()
