"""Best Excuse Wins: write one deadline excuse to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "The draft was done Monday, the apology took till Friday, "
    "and honestly the apology is the better document."
)
assert 1 <= len(EXCUSE) <= 140


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
