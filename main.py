"""Write a one-line excuse for a late reply to the entry file."""

from pathlib import Path

ENTRY = (
    "Sorry, I was waiting for a more put-together version of me "
    "to reply, but he left me on read too."
)


def self_check(entry: str) -> None:
    """Assert the entry satisfies the contest constraints."""
    assert "\n" not in entry, "entry must be one line"
    assert entry == entry.strip(), "entry must have no surrounding whitespace"
    assert len(entry) + 1 <= 160, "entry plus newline must fit in 160 characters"
    assert entry[-1] in ".!?", "entry must end with punctuation"
    assert "http" not in entry and "@" not in entry, "no links or handles allowed"
    assert "Sorry" in entry, "entry must read as an apology"
    assert "put-together version of me" in entry, "setup beat missing"
    assert "left me on read too" in entry, "punchline beat missing"


def main() -> None:
    self_check(ENTRY)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
