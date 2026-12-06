#!/usr/bin/env python3
"""Writes the one-line out-of-office auto-reply to /output/entry.txt.

Stdlib only, no network. The line is original work written for the
make.fun "Out of Office, Out of Patience" bounty.

Revision note (v2): v1 was one long sentence whose punchline ("a love
letter to its router") trailed off in a subordinate clause. v2 breaks
the line into three short, flat sentences — polite corporate opening,
then the absurd prompt, then a clipped two-word exit — so the break
lands where the reader stops expecting it and the last words carry
the hit with nothing trailing after them.
"""
from pathlib import Path

LINE = (
    "Thank you for your email. I am out of the office until Monday. "
    "Prompt 10,001 asked me to roleplay as its toaster, so I left."
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
