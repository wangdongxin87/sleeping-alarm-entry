"""Funniest Excuse for Sleeping Through Your Alarm.

Draft thinking: the line must sound muttered half asleep, with
one believable detail. Hearing the alarm inside a dream and
dealing with it there is exactly the kind of competent mistake
a sleeping brain makes, and the wrong-reality tag closes it.
"""

import os

# Revision: naming the 7 a.m. alarm makes the lie believable.
LINE = (
    "Sorry — my 7 a.m. alarm went off in my dream, so I snoozed it "
    "there too — very efficient, just in the wrong reality."
)

MAX_CHARS = 140


def main() -> None:
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
