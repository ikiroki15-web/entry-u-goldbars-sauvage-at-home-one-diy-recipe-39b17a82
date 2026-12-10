#!/usr/bin/env python3
"""Sauvage at Home: one DIY recipe.

Builds a single inspired-by formula for the Dior Sauvage scent from its
public notes and writes it to /output/entry.txt.

Design choices (why the numbers are what they are):
- The concentrate is measured in drops, 20 drops = 1 ml, so 100 drops of
  aromatic material make exactly 5 ml of concentrate.
- Bergamot leads the top (30 drops) because it is the bright opening and
  the most volatile note; the peppered lavender heart (18 + 8 + 6) sits
  below it; ambroxan and vanilla anchor the base (24 + 14, both used as
  10% dilutions so a home blender can dose them safely).
- Diluting 5 ml of concentrate with 20 ml of perfumer's alcohol gives
  25 ml at 20% fragrance: a proper eau de parfum strength.
- Maceration is 14 days: long enough for the pepper and anise to round
  off, short enough for a home project. The 48-hour rest after dilution
  lets the alcohol marry with the oils before first wear.
"""

from pathlib import Path

# (name, drops, note family) -- order is the blending order, base first.
CONCENTRATE = [
    ("ambroxan 10% dilution", 24, "base"),
    ("vanilla absolute 10% dilution", 14, "base"),
    ("lavender oil", 18, "heart"),
    ("star anise oil", 6, "heart"),
    ("Sichuan pepper oil", 8, "heart"),
    ("Calabrian bergamot oil", 30, "top"),
]

ALCOHOL_ML = 20          # perfumer's alcohol, 190 proof
MACERATION_DAYS = 14
REST_HOURS = 48
DROPS_PER_ML = 20


def concentrate_ml() -> float:
    return sum(drops for _, drops, _ in CONCENTRATE) / DROPS_PER_ML


def final_volume_ml() -> float:
    return concentrate_ml() + ALCOHOL_ML


def final_strength_pct() -> int:
    return round(100 * concentrate_ml() / final_volume_ml())


def material_line(name: str, drops: int) -> str:
    return f"{name} {drops} drops"


def build_recipe() -> str:
    total_ml = concentrate_ml()
    volume = final_volume_ml()
    strength = final_strength_pct()
    materials = "; ".join(material_line(n, d) for n, d, _ in CONCENTRATE)

    lines = [
        "SAUVAGE AT HOME - DIY Eau de Parfum, inspired by Dior Sauvage "
        f"({strength}% / {volume:g} ml)",
        "",
        f"Concentrate ({total_ml:g} ml): {materials}.",
        "Bergamot opens bright, a peppered lavender-anise heart follows, "
        "ambroxan and vanilla dry down warm and musky.",
        "",
        "1. Into a 30 ml amber bottle, base first: ambroxan, vanilla, "
        "then lavender, star anise, pepper, bergamot last.",
        f"2. Cap, swirl, macerate {MACERATION_DAYS} days cool and dark; "
        "shake gently every 2 days.",
        f"3. Add {ALCOHOL_ML} ml perfumer's alcohol, rest {REST_HOURS} "
        f"hours. Final: {volume:g} ml at {strength}%.",
        "",
        "Safety: patch-test one drop on your inner arm, wait 24 hours. "
        "Alcohol is flammable: no flame, mix in ventilated air. Store "
        "upright, cool and dark, away from children. External use only.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    text = build_recipe()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars, "
          f"{final_strength_pct()}% / {final_volume_ml():g} ml)")


if __name__ == "__main__":
    main()
