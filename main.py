"""Funniest excuse for sleeping through your alarm.

Thinking in this rebuild: the line should sound muttered by a
brain that is still half asleep, with one believable detail.
Naming the 7 a.m. alarm makes the lie specific. Hearing it inside
the dream and snoozing it there is exactly the competent mistake
a sleeping brain makes, and the wrong-reality tag closes the joke
without needing a second sentence.
"""

import os

LINE = (
    "Sorry — my 7 a.m. alarm went off inside my dream, so I snoozed it "
    "there too — very efficient of me, just in the wrong reality."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    assert 0 < len(line) <= MAX_CHARS, f"{len(line)} chars over {MAX_CHARS}"
    assert "\n" not in line, "entry must stay on a single line"
    assert "wrong reality" in line, "keep the closing tag"


def main() -> None:
    line = " ".join(LINE.split())
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
