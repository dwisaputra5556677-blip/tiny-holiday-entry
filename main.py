from pathlib import Path

ENTRY = "National Leftover Appreciation Day: reheat yesterday's rice and thank it for surviving your cooking."


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail loudly if it breaks bounty rules."""
    if not entry or "\n" in entry:
        raise ValueError("entry must be exactly one non-empty line")
    if len(entry) > 120:
        raise ValueError(f"entry is {len(entry)} characters; limit is 120")
    if "http://" in entry or "https://" in entry:
        raise ValueError("entry must not contain a URL")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
