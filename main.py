"""One-line entry for make.fun: Funniest One-Line Review of Your Own Life in 2026.

Writes the chosen line to /output/entry.txt with no trailing newline.
"""
from pathlib import Path

LINE = (
    "★★☆☆☆ — I hired an AI to run my life and a bot to grow my money, "
    "then got promoted to full-time supervisor of both."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise ValueError("entry must be one line of 1-200 characters")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
