#!/usr/bin/env python3
"""Refresh the GitHub and Hugging Face counts in _data/repositories.yml.

Repositories get `stars` and `forks` from the GitHub API; datasets get
`downloads` and `likes` from the Hugging Face API. Note that the Hub reports
downloads over the last 30 days rather than since the beginning, so that
number falls as well as rises.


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
GITHUB_API = "https://api.github.com/repos/{}"
HF_API = "https://huggingface.co/api/datasets/{}"
ATTEMPTS = 3
USER_AGENT = "al-folio-repo-stats"

# Which keys each kind of entry owns, and where its numbers come from.
KINDS = {
    "repo": ("stars", "forks"),
    "dataset": ("downloads", "likes"),
}

ENTRY_RE = re.compile(r"^(\s*)-\s+(repo|dataset):\s*(\S+)\s*$")
KEY_RE = re.compile(r"^(\s*)(stars|forks|downloads|likes):\s*(\d+)\s*$")


def fetch(kind: str, name: str) -> dict[str, int]:
    """Return the counts for one entry, retrying transient failures."""
    if kind == "dataset":
        url = HF_API.format(name)
        headers = {"Accept": "application/json", "User-Agent": USER_AGENT}
        extract = lambda p: {"downloads": int(p["downloads"]), "likes": int(p["likes"])}  # noqa: E731
    else:
        url = GITHUB_API.format(name)
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": USER_AGENT,
            "X-GitHub-Api-Version": "2022-11-28",
        }
        extract = lambda p: {"stars": int(p["stargazers_count"]), "forks": int(p["forks_count"])}  # noqa: E731

    request = urllib.request.Request(url, headers=headers)
    token = os.environ.get("GITHUB_TOKEN")
    if token and kind == "repo":
        request.add_header("Authorization", f"Bearer {token}")

    last_error: Exception | None = None
    for attempt in range(1, ATTEMPTS + 1):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                payload = json.load(response)
            return extract(payload)
        except urllib.error.HTTPError as error:
            # Permanent: renamed, deleted, or made private. A card on the page
            # now points at nothing, so stop retrying and say so. The Hub
            # answers 401 rather than 404 for a private dataset.
            if error.code in (401, 404):
                raise RuntimeError(f"HTTP {error.code} (renamed, deleted or private?)") from error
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

    # Split the file into one block of line indices per `- repo:`/`- dataset:`
    # entry, so a `stars:` line is only ever matched against the entry it
    # belongs to.
    blocks: list[tuple[str, str, int, int]] = []
    for index, line in enumerate(lines):
        match = ENTRY_RE.match(line)
        if match:
            if blocks:
                kind, name, start, _ = blocks[-1]
                blocks[-1] = (kind, name, start, index)
            blocks.append((match.group(2), match.group(3), index, len(lines)))

    if not blocks:
        print(f"ERROR: no `- repo:` or `- dataset:` entries found in {DATA_FILE}")
        return 1

    changed = 0
    failed: list[str] = []

    for position in range(len(blocks)):
        kind, repo, start, end = blocks[position]
        try:
            wanted = fetch(kind, repo)
        except Exception as error:  # noqa: BLE001 - reported, not raised
            print(f"!! {repo}: {error}")
            failed.append(repo)
            continue

        seen: set[str] = set()
        updates: list[str] = []

        for index in range(start, end):
            match = KEY_RE.match(lines[index])
            if not match:
                continue
            indent, key, current = match.groups()
            if key not in wanted:
                # e.g. a stray `likes:` under a repository — not ours to touch.
                continue
            seen.add(key)
            if int(current) != wanted[key]:
                lines[index] = f"{indent}{key}: {wanted[key]}"
                updates.append(f"{key} {current} -> {wanted[key]}")

        missing = [key for key in KINDS[kind] if key not in seen]
        if missing:
            # An entry added to the data file without counts: give it some.
            # Insert straight after the entry's own last key, walking back over
            # the blank line that separates entries and over anything less
            # indented than a key of this entry — the `repos:` that starts the
            # next section sits between the final dataset and the first repo,
            # and counts appended after it would belong to neither.
            entry_indent = len(lines[start]) - len(lines[start].lstrip())
            child_indent = entry_indent + 2
            insert_at = end
            while insert_at > start + 1:
                probe = lines[insert_at - 1]
                if not probe.strip():
                    insert_at -= 1
                    continue
                if len(probe) - len(probe.lstrip()) < child_indent:
                    insert_at -= 1
                    continue
                break
            indent = " " * child_indent
            for key in missing:
                lines.insert(insert_at, f"{indent}{key}: {wanted[key]}")
                insert_at += 1
                updates.append(f"{key} added as {wanted[key]}")
            # Inserting shifted every later line down. Move the remaining
            # blocks' indices to match rather than rescanning the file, which
            # would re-fetch every repository and burn the rate limit.
            for later in range(position + 1, len(blocks)):
                later_kind, later_name, later_start, later_end = blocks[later]
                blocks[later] = (
                    later_kind,
                    later_name,
                    later_start + len(missing),
                    later_end + len(missing),
                )

        if updates:
            changed += 1
            print(f"   {repo}: {', '.join(updates)}")
        else:
            summary = ", ".join(f"{value} {key}" for key, value in wanted.items())
            print(f"   {repo}: unchanged ({summary})")

    if changed:
        DATA_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"\nUpdated {changed} entr{'y' if changed == 1 else 'ies'} in {DATA_FILE.name}.")
    else:
        print(f"\nNo changes to {DATA_FILE.name}.")

    if failed:
        print(f"\nERROR: could not read {len(failed)} entr{'y' if len(failed) == 1 else 'ies'}: {', '.join(failed)}")
        print("An entry that 404s is a dead card on the repositories page — check it.")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
