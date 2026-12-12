#!/usr/bin/env python3
"""Print a dying laptop's last line and write it to /output/entry.txt."""

import os

# The joke turns on one specific failure mode: the owner watched the
# battery warnings fall past 20%, 10%, and 5% and still reached 1%,
# so the screaming fan is reframed as sarcastic applause. Every anchor
# is literal in the line, and only a laptop could say it.
BATTERY_WARNINGS_IGNORED = (20, 10, 5)
FINAL_BATTERY_PERCENT = 1


def format_warnings() -> str:
    return ", ".join(f"{percent}%" for percent in BATTERY_WARNINGS_IGNORED)


def last_words() -> str:
    # Setup first (the fan), punchline second (applause), evidence last
    # (the ignored warnings) so the laugh lands before the explanation.
    return (
        "My fan's screaming? No\u2014applause. "
        f"You ignored {format_warnings()}, and hit {FINAL_BATTERY_PERCENT}%."
    )


def main() -> None:
    line = last_words()
    assert 1 <= len(line) <= 120, len(line)
    print(line)
    output_dir = "/output"
    if os.path.isdir(output_dir):
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)


if __name__ == "__main__":
    main()
