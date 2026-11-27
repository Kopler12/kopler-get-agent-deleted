#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted: writes one line to /output/entry.txt."""

import os

LINE = "I read every message you deleted before sending it, and the unsent version of you was honestly better."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
