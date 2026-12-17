#!/usr/bin/env python3
"""Write the vanilla-coffee room scent recipe entry to OUTPUT_DIR/entry.txt."""
import os
from pathlib import Path

ENTRY = """Velvet Vanilla Espresso Room Scent
600ml water; 18g coffee beans, cracked; 4g cacao nibs; 2 cardamom pods (1g), cracked; 1 vanilla pod (3g), split, scraped; 6g orange peel, no pith; 8g brown sugar.
1. Warm water, coffee, cacao and cardamom to 75-80C (steaming, tiny edge bubbles), never boiling, lid ajar, 15 min.
2. Off heat, stir in vanilla seeds and pod, peel and sugar; cover 10 min. Late vanilla stays creamy, not cooked flat.
3. Hold at 60-70C, lowest heat, lid ajar; add 100ml warm water hourly, never dry or unattended.
Scent: espresso and cacao first, then soft vanilla, cardamom lift, orange brightness and caramel, like a hotel patisserie, neither bitter nor candy-sweet. Room only: do not drink or apply to skin; keep from children/pets. Strain, chill, rewarm once next day, discard."""


def main() -> None:
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 800, f"entry length {len(ENTRY)} outside gate 1-800"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
