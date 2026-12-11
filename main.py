"""A dog's one-line Yelp review of living with its owner."""

from pathlib import Path

ENTRY = (
    "★★★★☆ He locks the bathroom against an audience of one and eats steak "
    "like theatre, but his hoodie pocket always pays a cheese tax — flawed hotel, "
    "rebooking nightly."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.startswith("★"), ENTRY
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
