"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "You hit my snooze nine times yesterday, so at 7:00 I hit my own, "
    "dreamed I was a rooster, and woke at 7:42 calling us even."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
