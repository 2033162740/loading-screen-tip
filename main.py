from pathlib import Path
import re

LINE = "Clearing your inbox before midnight does not save your progress; it only alerts the server that you are still awake."
MAX_WORDS = 25


def validate(line: str, max_words: int = MAX_WORDS) -> int:
    if not line or not line.strip():
        raise ValueError("Line must be non-empty.")
    if "\n" in line or "\r" in line:
        raise ValueError("Line must be a single line.")
    if line != line.strip():
        raise ValueError("Line must not have leading or trailing whitespace.")

    sentences = [s for s in re.split(r"[.!?]+(?:\s+|$)", line) if s.strip()]
    if len(sentences) != 1 or line[-1] not in ".!?":
        raise ValueError("Line must be a single sentence.")

    words = line.split()
    if len(words) > max_words:
        raise ValueError(f"Line exceeds {max_words} words ({len(words)} words).")

    return len(words)


def main() -> None:
    word_count = validate(LINE, MAX_WORDS)

    out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE, encoding="utf-8")
    print(f"Wrote {word_count} words to {out_path}")


if __name__ == "__main__":
    main()
