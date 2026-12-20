#!/usr/bin/env python3
"""Write one out-of-office auto-reply line to entry.txt.

Revision notes: the first draft (a sticky note as my replacement)
leaned on a familiar "object covers for me" trope. This version
splits the author into three selves in three short beats -- Past Me
caused this, Future Me will pay for it, and Present Me is physically
incapable of typing a reply, because both hands are busy with mango.
Ending on "both hands" makes the unavailability visual and final.
"""

import os
from pathlib import Path

LINE = (
    "Out until Monday. Past Me approved this. Future Me is furious. "
    "Present Me is in a hammock, eating mango with both hands."
)


def main() -> int:
    # Gate guardrails: exactly one line, 1-200 characters, not blank.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() == LINE and LINE.strip()

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
