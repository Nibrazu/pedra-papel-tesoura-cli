import re
from pathlib import Path

LOG_FILE = Path("logs/app.log")

RE = re.compile(r"SCORE_UPDATE player=(\d+) pc=(\d+)")

def load_score():
    if not LOG_FILE.exists():
        return 0, 0

    last = None

    for line in LOG_FILE.read_text(encoding="utf-8", errors="ignore").splitlines():
        m = RE.search(line)
        if m:
            last = (int(m.group(1)), int(m.group(2)))

    return last if last else (0, 0)