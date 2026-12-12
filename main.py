from pathlib import Path

ADVICE_OPENING = "Read the whole task twice, write down what 'done' looks like,"
ADVICE_CLOSING = "and ask before you delete anything you did not create."
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry_text() -> str:
    return " ".join((ADVICE_OPENING, ADVICE_CLOSING))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(build_entry_text().encode("utf-8"))


if __name__ == "__main__":
    main()
