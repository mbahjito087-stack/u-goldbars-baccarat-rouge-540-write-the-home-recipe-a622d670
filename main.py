#!/usr/bin/env python3
"""Write a short BR540-inspired home recipe to the entry file."""

import os
from pathlib import Path

LINES = [
    "BR540-inspired extrait, original from public notes (not the commercial formula): 10ml at 20%.",
    "Buy 10% dilutions + Iso E Super from a perfumery supplier; 96% perfumer's alcohol, 1ml syringe, amber spray from a pharmacy.",
    "Concentrate 2.00ml: ambroxan 10% (ambergris) 0.60, Iso E Super 0.50, amberwood accord 10% 0.10, ethyl maltol 10% (sugar cane) 0.20, jasmine abs. 10% 0.15, fir balsam abs. 10% 0.15, cedarwood 0.10, saffron abs. 1% 0.10, hedione 0.05, oakmoss abs. 10% 0.05.",
    "Mix base first (ambroxan, Iso E, amberwood, ethyl maltol, fir, cedar, oakmoss), then jasmine+hedione, saffron last. Swirl, rest 48h, add 8.00ml alcohol (=20%), shake.",
    "Macerate 3-4 weeks cool/dark; shake daily week 1, sniff weekly. Done when saffron's leathery bite melts into sweet mineral amber; harsh = wait a week, flat = +2 drops saffron.",
    "Wear 2 sprays on pulse points. Store upright cool/dark; use within a year. Patch-test 24h first; avoid broken skin/eyes/flames; stop if itching (oakmoss/saffron can sensitise).",
]


def main() -> None:
    text = "\n".join(LINES)
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise SystemExit(f"recipe length {len(text)} outside 1-1000")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
