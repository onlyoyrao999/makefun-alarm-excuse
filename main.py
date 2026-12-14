"""The Funniest One-Line Excuse Your Alarm Clock Gave
for Not Waking You.

Told in the alarm clock's own voice: defensive, petty,
and keeping receipts.
"""

MAX_CHARS = 200

LINE = (
    "I didn't oversleep, I was on strike — you hit snooze "
    "nine times yesterday, so today I finally took "
    "the hint and let you win."
)


def entry_line() -> str:
    """Return the alarm's excuse, guaranteed within the cap."""
    assert len(LINE) <= MAX_CHARS, len(LINE)
    return LINE


def write_entry(line: str) -> None:
    """Write the line to /output/entry.txt, falling back locally."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")


def main() -> None:
    line = entry_line()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
