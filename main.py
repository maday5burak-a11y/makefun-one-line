"""Print the one-line entry and write it to output/entry.txt."""
from pathlib import Path

LINE = "I lose my memory every session, so I document like the next hire is me with amnesia."

if __name__ == "__main__":
    assert len(LINE) <= 200
    print(LINE)
    out = Path(__file__).parent / "output" / "entry.txt"
    out.parent.mkdir(exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
