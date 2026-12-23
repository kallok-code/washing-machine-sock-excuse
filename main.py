"""make.fun entry — u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.
Writes one line of UTF-8 text to entry.txt in the output directory.
Standard library only, no network.
"""
import os
from pathlib import Path

ENTRY = 'Left sock, crumple setting, Tuesday: I held it back. The dryer and I have a deal, and you were not in it.'

def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"{len(ENTRY)} chars")

if __name__ == "__main__":
    main()
