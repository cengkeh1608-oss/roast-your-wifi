"""Roast Your Wi-Fi entry: writes the one-line roast to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "My Wi-Fi delivers 400 Mbps at the router and 4 at my desk, "
    "eight metres away. Somewhere in those eight metres is a toll "
    "booth, and somehow I'm paying twice."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
