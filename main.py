"""make.fun entry: washing machine's one-line sock excuse (<=160 chars)."""
import os
from pathlib import Path

LINE = (
    "Left sock, crumple setting, Tuesday: I held it back. "
    "The dryer and I have a deal, and you were not in it."
)


def write_entry() -> int:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_text(LINE, encoding="utf-8")
    return len(LINE)


if __name__ == "__main__":
    count = write_entry()
    assert 1 <= count <= 160
    print(f"wrote entry.txt ({count} chars)")
