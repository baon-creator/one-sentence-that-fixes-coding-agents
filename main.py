#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt sentence to /output/entry.txt: a direct
instruction that stops a coding agent from calling a hallucinated API
by forcing it to verify the real signature first and paste only a call
it actually checked.

Deterministic, standard library only, no network, no randomness.
"""

import os

ENTRY = (
    "Before calling any library function, check its signature in the "
    "installed package or docs and paste only the call you verified; "
    "never write one from memory."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    # Gate: entry must be UTF-8 text, 1-200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
