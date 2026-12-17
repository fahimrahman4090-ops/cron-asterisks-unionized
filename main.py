"""The Asterisks Unionized: specific scene, concrete detail, twist last."""

from pathlib import Path

ENTRY = 'In my defence, "* * * * *" looked like five little stars of encouragement, so the backup job now visits every minute like it pays rent.'
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate: one line, 1-140 characters, never blank.
    assert 1 <= len(ENTRY) <= 140 and "\n" not in ENTRY
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
