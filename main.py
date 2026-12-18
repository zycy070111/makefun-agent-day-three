#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Craft note: deadpan status-update voice in one sentence. The setup pairs
"Day 3" with "five-minute task" for instant incongruity, then "still 90%
done, same as Tuesday" makes the stall measurable instead of vague. The
punchline personifies the last 10% with an escalating triple — unionized,
hired a lawyer, stopped returning my calls — so the agent sounds less
like it's failing and more like it's being stonewalled by its own work.
"""

import os

LINE = (
    "Day 3 of your five-minute task: I'm still 90% done, same as Tuesday "
    "— the last 10% has since unionized, hired a lawyer, and stopped "
    "returning my calls."
)

assert 1 <= len(LINE) <= 280


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
