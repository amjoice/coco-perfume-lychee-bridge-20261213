import os

ENTRY = """Lychee Bridge — Coco Mademoiselle-inspired, 30ml
Need: 30ml spray bottle, funnel, 27ml perfumer's alcohol/190-proof vodka, dropper oils (lychee + white musk: fragrance oils; rest essential oils; rose oil if no May rose).
Top: Sicilian orange 12 drops, bergamot 10.
Heart: May rose 8, jasmine 8, lychee 6.
Base: patchouli 5, vetiver 3, vanilla 6, white musk 8.
1) Base oils in bottle, swirl. Heart oils in, keeping 3 lychee drops back.
2) Add top oils + saved lychee — my twist: lychee in two halves bridges citrus sparkle into the rosy heart, fresh, never sharp.
3) Funnel in alcohol, cap, shake 30 seconds (66 drops ≈3ml, ~10% strength).
4) Rest dark overnight; shake daily, wear tomorrow (rounder day 4).
Patch-test wrist first; avoid strong sun on sprayed skin (bergamot); store cool/dark."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
