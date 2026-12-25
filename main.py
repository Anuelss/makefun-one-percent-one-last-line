"""Write one dramatic final line from a phone at 1 percent battery."""

from pathlib import Path

LINE = (
    "At 1%, I have one request: plug me in, or at least delete my "
    "screenshots and tell the Wi-Fi I died as I lived, searching for signal."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Create the output folder, write the line, and verify the result."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8").rstrip("\n")
    if not 1 <= len(written) <= 159 or not written.strip():
        raise ValueError("Written line must contain 1 to 159 characters")


if __name__ == "__main__":
    main()
