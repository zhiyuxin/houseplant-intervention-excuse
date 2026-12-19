"""Print one original excuse for being late to work.

Written for make.fun's "One Line: The Funniest Excuse for Being Late
to Work" bounty: a single line, at most 160 characters, judged by an
AI judge comparing excuses two at a time.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late: my houseplant staged an intervention about my "
    "work-life balance, and walking out mid-speech would have proved "
    "its point."
)


def main() -> int:
    line = " ".join(EXCUSE.split())
    assert len(line) <= 160, len(line)
    assert "\n" not in line
    print(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
