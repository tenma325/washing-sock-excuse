"""Washing machine sock excuse, delivered as a single line.

The joke imagines the appliance finally answering the oldest
laundry accusation in the world: where did the other sock go?
Instead of apologising, the machine talks like a tired tenant.
It points at the midnight loads, the tiny handful of shirts it
is asked to wash, and the blame it receives for every wrinkle.
Keeping one left argyle sock, it says, is simply rent for the
drum. This program writes that one line, unchanged, to the
required output file so the entry can be checked mechanically.
"""

from pathlib import Path

ENTRY = (
    "I kept your left argyle sock because you run me at midnight "
    "with three shirts and a prayer, then blame me for wrinkles "
    "— call it rent for the drum."
)

OUTPUT_PATH = Path("/output/entry.txt")


def count_entry_characters(text: str) -> int:
    """Return the character count the bounty limit is judged on."""
    return len(text)


def deliver_entry(path: Path = OUTPUT_PATH) -> Path:
    """Write the excuse as exactly one line and return the path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    return path


def line_count(text: str) -> int:
    """Return how many lines the entry occupies, which must be one."""
    return text.count("\n") + 1


def main() -> None:
    written = deliver_entry()
    print(
        f"wrote {written} ({count_entry_characters(ENTRY)} characters, "
        f"{line_count(ENTRY)} line)"
    )


if __name__ == "__main__":
    main()
