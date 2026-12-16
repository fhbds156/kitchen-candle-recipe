#!/usr/bin/env python3
"""Write an original inspired-by Mahogany Teakwood candle recipe card."""

import os
from pathlib import Path

RECIPE = """Mahogany Teakwood, inspired-by (original blend, not the proprietary formula)
Makes one 300 ml jar candle, 80 mm across. Weigh on a kitchen scale; check temperatures with a thermometer.
Need: 200 g soy wax flakes; 16 g fragrance oils total (8% of wax weight): 6 g rich mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender; one CD-14 cotton wick, 15 cm, with stick-on tab. Total pour: 216 g.
1. Stick wick dead centre in a clean, dry, warmed jar; peg it upright across the rim.
2. Melt wax in a jug in simmering water to 80°C/176°F, never over direct heat. Take off heat.
3. Cool to 65°C/149°F, add all fragrance oils, stir gently 2 minutes. Woods are the body; lavender is only a cool lift on top.
4. Cool to 55°C/131°F, pour slowly down the side, leaving 1 cm headspace. Re-centre wick.
5. Leave undisturbed 24 hours, then lid. Cure 10-14 days before lighting; soy throws scent far better cured.
Safety: trim wick to 5 mm before every burn and never leave a lit candle unattended.
"""


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000 or not RECIPE.strip():
        raise SystemExit(f"recipe length {len(RECIPE)} outside 1-1000 gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    target.chmod(0o644)
    if target.read_text(encoding="utf-8") != RECIPE:
        raise SystemExit("read-back mismatch")
    print(f"wrote {target} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
