#!/usr/bin/env python3
"""Independent self-audit for SINYAL PAGI slot-2 entry.png.
Checks: size/bytes, 12-candle count (flame-colour components in the
hero scene), sea ring on 4 sides inside the map viewport, pin audit
from pins.json, canon unit strings in render.py."""
import json, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
img = Image.open(os.path.join(HERE, "entry.png")).convert("RGB")
px = img.load()
print("size:", img.size, "bytes:", os.path.getsize(os.path.join(HERE, "entry.png")))

# --- candles: flame colour (255,176,66) components in hero scene band
FLAME = (255, 176, 66)
seen = set()
comps = 0
for y in range(71, 199):
    for x in range(15, 1010):
        if px[x, y] == FLAME and (x, y) not in seen:
            comps += 1
            stack = [(x, y)]
            while stack:
                cx, cy = stack.pop()
                if (cx, cy) in seen or px[cx, cy] != FLAME:
                    continue
                seen.add((cx, cy))
                stack += [(cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)]
print("candle flames counted:", comps)

# --- sea ring: LAND-coloured pixels inside the map viewport
VX, VY, VW, VH = 26, 798, 330, 164
LAND = (243, 241, 233)
minl = minr = mint = minb = 10 ** 9
found = 0
for y in range(VY, VY + VH):
    for x in range(VX, VX + VW):
        if px[x, y] == LAND:
            found += 1
            minl = min(minl, x - VX)
            minr = min(minr, VX + VW - 1 - x)
            mint = min(mint, y - VY)
            minb = min(minb, VY + VH - 1 - y)
print(f"land px in viewport: {found}; sea ring L/R/T/B = {minl}/{minr}/{mint}/{minb} px")

# --- pins
pins = json.load(open(os.path.join(HERE, "pins.json")))
print("pins in-land:", sum(1 for p in pins["pins"] if p["in_land"]), "/13;",
      "max nudge px:", max(p["nudge_px"] for p in pins["pins"]),
      "; min disc gap px:", pins["min_disc_gap_px"])

# --- canon strings in the drawing program
src = open(os.path.join(HERE, "render.py")).read()
for s in ["€1.79BN", "€90BN", "1,146,474", "2,862,400", "12,500", "6,166",
          "13:17 CST", "1961", "5.5-3.5"]:
    print(f"canon string {s!r}:", "OK" if s in src else "MISSING")
print("bad unit '€1.79M ' present:", "€1.79M " in src.replace("€1.79BN", ""))
