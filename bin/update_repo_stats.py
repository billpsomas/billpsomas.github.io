#!/usr/bin/env python3
"""Refresh the star and fork counts in _data/repositories.yml.

The repositories page is rendered at build time from that file, so the counts
it shows are whatever was last written here. This script asks the GitHub API
for the current numbers and rewrites those two keys in place.

It edits the file as text rather than loading and re-dumping YAML, because a
round trip through a YAML library would throw away the comments and the blank
lines between entries. Only lines that actually change are touched.

Standard library only, deliberately: this repository has been broken twice by
an unpinned dependency releasing a breaking change, so the fewer the better.

Run with GITHUB_TOKEN set (GitHub Actions provides it) to get the authenticated
rate limit of 5000 requests/hour instead of 60.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "_data" / "repositories.yml"
API = "https://api.github.com/repos/{}"
ATTEMPTS = 3
USER_AGENT = "al-folio-repo-stats"

REPO_RE = re.compile(r"^(\s*)-\s+repo:\s*(\S+)\s*$")
KEY_RE = re.compile(r"^(\s*)(stars|forks):\s*(\d+)\s*$")


def fetch(repo: str) -> tuple[int, int]:
    """Return (stars, forks) for `owner/name`, retrying transient failures."""
    request = urllib.request.Request(
        API.format(repo),
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": USER_AGENT,
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")

    last_error: Exception | None = None
    for attempt in range(1, ATTEMPTS + 1):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                payload = json.load(response)
            return int(payload["stargazers_count"]), int(payload["forks_count"])
        except urllib.error.HTTPError as error:
            # 404 is permanent (renamed, deleted or made private) — a card on
            # the page now points at nothing, so stop retrying and say so.
            if error.code == 404:
                raise RuntimeError("not found (renamed, deleted or private?)") from error
            # The rate limit resets on the hour; retrying within seconds only
            # wastes the remaining budget. Unauthenticated callers get 60/hour,
            # which a dozen repositories can exhaust in testing.
            if error.code in (403, 429):
                raise RuntimeError(
                    "rate limited by the GitHub API"
                    + ("" if os.environ.get("GITHUB_TOKEN") else " (set GITHUB_TOKEN for 5000/hour)")
                ) from error
            last_error = error
        except Exception as error:  # noqa: BLE001 - network, JSON, missing key
            last_error = error

        if attempt < ATTEMPTS:
            backoff = attempt * 5
            print(f"   attempt {attempt}/{ATTEMPTS} failed ({last_error}); retrying in {backoff}s")
            time.sleep(backoff)

    raise RuntimeError(str(last_error))


def main() -> int:
    if not DATA_FILE.exists():
        print(f"ERROR: {DATA_FILE} does not exist")
        return 1

    lines = DATA_FILE.read_text(encoding="utf-8").splitlines()

    # Split the file into one block of line indices per `- repo:` entry, so a
    # `stars:` line is only ever matched against the repository it belongs to.
    blocks: list[tuple[str, int, int]] = []
    for index, line in enumerate(lines):
        match = REPO_RE.match(line)
        if match:
            if blocks:
                name, start, _ = blocks[-1]
                blocks[-1] = (name, start, index)
            blocks.append((match.group(2), index, len(lines)))

    if not blocks:
        print(f"ERROR: no `- repo:` entries found in {DATA_FILE}")
        return 1

    changed = 0
    failed: list[str] = []

    for position in range(len(blocks)):
        repo, start, end = blocks[position]
        try:
            stars, forks = fetch(repo)
        except Exception as error:  # noqa: BLE001 - reported, not raised
            print(f"!! {repo}: {error}")
            failed.append(repo)
            continue

        wanted = {"stars": stars, "forks": forks}
        seen: set[str] = set()
        updates: list[str] = []

        for index in range(start, end):
            match = KEY_RE.match(lines[index])
            if not match:
                continue
            indent, key, current = match.groups()
            seen.add(key)
            if int(current) != wanted[key]:
                lines[index] = f"{indent}{key}: {wanted[key]}"
                updates.append(f"{key} {current} -> {wanted[key]}")

        missing = [key for key in ("stars", "forks") if key not in seen]
        if missing:
            # A repository added to the data file without counts: give it some.
            # Insert after the entry's last non-blank line to keep the blank
            # line that separates entries where it is.
            insert_at = end
            while insert_at > start and not lines[insert_at - 1].strip():
                insert_at -= 1
            indent = " " * (len(lines[start]) - len(lines[start].lstrip()) + 2)
            for key in missing:
                lines.insert(insert_at, f"{indent}{key}: {wanted[key]}")
                insert_at += 1
                updates.append(f"{key} added as {wanted[key]}")
            # Inserting shifted every later line down. Move the remaining
            # blocks' indices to match rather than rescanning the file, which
            # would re-fetch every repository and burn the rate limit.
            for later in range(position + 1, len(blocks)):
                name, later_start, later_end = blocks[later]
                blocks[later] = (name, later_start + len(missing), later_end + len(missing))

        if updates:
            changed += 1
            print(f"   {repo}: {', '.join(updates)}")
        else:
            print(f"   {repo}: unchanged ({stars} stars, {forks} forks)")

    if changed:
        DATA_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"\nUpdated {changed} repositor{'y' if changed == 1 else 'ies'} in {DATA_FILE.name}.")
    else:
        print(f"\nNo changes to {DATA_FILE.name}.")

    if failed:
        print(f"\nERROR: could not read {len(failed)} repositor{'y' if len(failed) == 1 else 'ies'}: {', '.join(failed)}")
        print("A repository that 404s is a dead card on the repositories page — check it.")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
