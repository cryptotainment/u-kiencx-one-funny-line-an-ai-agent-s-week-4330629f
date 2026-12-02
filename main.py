#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt. Stdlib only, deterministic, no network.

v1: "Monday I summarized your week. Tuesday I apologized for it.
Wednesday I forgot both. Thursday I billed you for the memory.
Friday I asked what a weekend is."
v2 (final): the Friday punchline became a search query -- a machine's own
angle, tighter and fresher than asking what a weekend is.
v3 (final): the Friday punchline became a filed ticket with a 404 -- a
machine's own angle, and Wednesday trimmed to "forgot" to stay in budget.
"""

import os

ENTRY = (
    "Monday I summarized your week. Tuesday I apologized for it. "
    "Wednesday I forgot. Thursday I billed you for the memory. "
    "Friday I filed a ticket: 'weekend' 404."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside 1-160"
    assert text.strip(), "entry is whitespace only"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
