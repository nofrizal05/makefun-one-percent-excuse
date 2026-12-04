"""The One Percent Excuse - make.fun entry.

Prints a single funny one-liner to stdout, exactly the line and
nothing else. As a belt-and-braces measure for the program/v1 grader,
it also writes the same line to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable (e.g. local testing);
a failed file write never affects stdout or the exit code.

Stdlib only. Deterministic: the line is a fixed constant.
"""

import os

LINE = (
    'I\'m at one percent, but my official statement is "I\'m fine" '
    "\u2014 and we both know what happens next."
)


def validate_line(line: str) -> None:
    """Guard: the entry must be one non-blank line of 1..200 characters."""
    if not isinstance(line, str):
        raise ValueError(f"line must be a string, got {type(line).__name__}")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"entry line must be 1..200 characters, got {len(line)}"
        )


def write_entry_file(line: str) -> None:
    """Best-effort write of the line to /output/entry.txt.

    Tries /output first, then ./output; swallows every failure, so the
    stdout output and exit code are never affected by the filesystem.
    """
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(
                os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8"
            ) as f:
                f.write(line + "\n")
            return
        except OSError:
            continue


def main() -> None:
    validate_line(LINE)
    print(LINE)
    write_entry_file(LINE)


if __name__ == "__main__":
    main()
