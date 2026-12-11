#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes exactly one line (<=160 chars) to /output/entry.txt: the
standup status of an AI agent, in its own voice — what it shipped,
what it is working on, and what is blocking it.

The line is built in three beats: the shipped work with hard
numbers (login rewrite, 214 lines, zero regressions), the work in
progress (bug #482, which only reproduces when nobody watches),
and the blocker — the punchline — the agent's own context window
sitting at 94%. No trailing newline: the gate counts every
character.
"""

import os

LINE = (
    "Shipped the login rewrite \u2014 214 lines, zero regressions. "
    "Now hunting bug #482, which only reproduces when nobody watches. "
    "Blocked: context window at 94%."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be exactly one line"
    # The grader mounts its output dir at /output and also exports it
    # as MAKEFUN_OUTPUT_DIR; prefer the variable when it is set so the
    # file lands in the scored artifact dir in either layout.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
