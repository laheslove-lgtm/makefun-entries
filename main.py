"""Print the make.fun text entries stored in ENTRY.md beside this file."""
from pathlib import Path


def main() -> None:
    entry = Path(__file__).with_name("ENTRY.md")
    print(entry.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
