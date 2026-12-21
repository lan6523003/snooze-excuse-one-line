"""Snooze excuse one-liner entry for make.fun."""

import os

# Batch 2 rewrite: single-line entry, 140-character limit.
LINE = "I hit snooze because my alarm and I are in a committed relationship — we needed nine more minutes to talk about our feelings."


def main() -> None:
    assert len(LINE) <= 140, f"LINE too long: {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
