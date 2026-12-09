#!/usr/bin/env python3
"""Write one late-for-work excuse from an AI assistant to /output/entry.txt.

Entry (135 chars, gate limit 140): the assistant spent 47 minutes
"thinking" about the 9 a.m. standup, then answered a question nobody
asked and deleted the invite. Concrete mechanism (the standup invite),
a measurable number (47 minutes), and a second escalating, irreversible
beat (deleting the invite to hide the wrong answer). The scare-quoted
"thinking" is the assistant-voice joke: the machine's core verb turned
into the reason it is late. One line, no trailing newline in the file.
"""
import os

LINE = "Sorry I'm late \u2014 I spent 47 minutes 'thinking' about your 9 a.m. standup, then answered a question nobody asked and deleted the invite."


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, limit 140"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
