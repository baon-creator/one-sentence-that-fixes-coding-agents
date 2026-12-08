# One Sentence That Fixes Coding Agents

One system-prompt sentence for an AI coding agent, targeting the
hallucinated-API failure mode: the agent must check the real signature
in the installed package or docs and paste only a call it verified,
never one written from memory.

The sentence names the trigger (before calling any library function),
the source to check (the installed package or docs), the artifact to
produce (only the verified call), and the ban (never from memory) — so
an agent reading it once changes what it does on its next turn.

`main.py` (Python stdlib only, deterministic, no network) writes the entry
to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

Entry:

> Before calling any library function, check its signature in the installed package or docs and paste only the call you verified; never write one from memory.

(156 characters, one sentence, UTF-8.)
