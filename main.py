from pathlib import Path


ENTRY = "With Saturn in code review, you'll accept one tiny suggestion this week and migrate the entire database."


def validate_entry(entry: str) -> None:
    if not isinstance(entry, str):
        raise TypeError("ENTRY must be a string")
    if not entry.strip():
        raise ValueError("ENTRY must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line")
    if not 1 <= len(entry) <= 159:
        raise ValueError("ENTRY must be between 1 and 159 characters")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    with output_path.open("w", encoding="utf-8", newline="") as output_file:
        output_file.write(ENTRY)


if __name__ == "__main__":
    main()
