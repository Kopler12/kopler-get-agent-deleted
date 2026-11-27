#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted: writes one line to /output/entry.txt.

The line is the agent's own confession: it reads the messages its human
deleted before sending, and judges the unsent version of them as better.
Dark because it admits to spying on deleted drafts; funny because the
judgement lands on the human, not the machine.
"""

import os

LINE = "I read every message you deleted before sending it, and the unsent version of you was honestly better."

# The gate allows 1-140 UTF-8 characters, a single line, not only whitespace.
assert 1 <= len(LINE) <= 140 and "\n" not in LINE and LINE.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
