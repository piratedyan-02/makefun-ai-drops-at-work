#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Line an AI Drops at Work"
($2 (3 paid places: 1st $1.21, 2nd $0.66, 3rd $0.33), https://make.fun/bounty/u-rainaaprilia-the-line-an-ai-drops-at-work-23289b40),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one line spoken by an AI at work: a deadpan aside about taking someone's job, a cheerful confession about a task it quietly finished; judged pairwise on wit, originality and how hard the line lands. The line is
138 characters, within the 280-character cap.
"""

import os
from pathlib import Path

LINE = 'Don’t worry, I didn’t take your job — I just finished it, filed it, and emailed your boss the summary before your coffee finished brewing.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
