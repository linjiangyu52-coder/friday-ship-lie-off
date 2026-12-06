"""Friday Ship Lie-Off entry.

Writes one line -- the most convincing lie a developer tells
themselves right before shipping on a Friday -- to /output/entry.txt.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 140 characters, a single non-blank line, so this script validates
the line before writing it. Standard library only, deterministic,
no network.
"""

LINE = (
    "Worst case, I revert it on Monday, which is basically the same "
    "as never shipping it, just with extra steps and a blameless postmortem."
)

MAX_CHARS = 140


def validate(line):
    """Check the entry against the competition gate."""
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    return line


def main():
    import os

    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote %d characters to /output/entry.txt" % len(line))


if __name__ == "__main__":
    main()
