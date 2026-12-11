#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one recipe to /output/entry.txt (1-1000 chars, UTF-8): an
original inspired-by home blend built from the public notes of
Baccarat Rouge 540 — saffron and jasmine on top, amberwood and
ambergris in the heart, fir balsam, cedar, sugar cane, ambroxan and
oakmoss in the base — with proportions, order, dilution, maceration,
and plain notes on wearing and storing it. Stdlib only.

The blend: a 10 ml bottle at 20%, mixed top notes first, then heart,
then base, rested three weeks in the dark. The saffron is the sparkle,
the amberwood is the spine, and the balsam is what makes it last.
"""

import os

ENTRY = (
    "Home Baccarat Rouge 540 (inspired-by, 10 ml). Base: 7 ml perfumer's "
    "alcohol. Blend: saffron infusion 4 drops, jasmine absolute 3 drops, "
    "amberwood 6 drops, ambergris accord 4 drops, fir balsam 3 drops, "
    "cedarwood 4 drops, ambroxan 2 drops, oakmoss absolute 1 drop, "
    "sugar-cane note 2 drops. Stir in the order listed, top notes first, "
    "then heart, then base. Dilute to 20% with alcohol and rest 10 "
    "minutes. Macerate sealed in the dark for 3 weeks, shaking once a "
    "week. Apply 1 spray to warm skin; store cool and dark. It settles "
    "after a month: saffron brightens first, amberwood lasts longest."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
