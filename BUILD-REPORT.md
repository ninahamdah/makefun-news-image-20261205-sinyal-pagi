# BUILD REPORT — SINYAL PAGI (News Image 5 Des, slot 2)

Built fresh in this directory (slot2-v2) on 2026-12-07, against the
locked canon `KANON-5des-terkunci.md` (41 items). Nothing was copied
from slot2-sinyal-pagi; the turn-#3 loader pattern (stdlib `main.py` +
`render.py`) was re-implemented from scratch for this design family:
cold white paper, grotesk sans extra-bold black headlines, signal
yellow accent — deliberately unlike THE SATURDAY LEDGER.

## Artifact
- entry.png: 1024×1024, **199,130 bytes** (limit 1 MiB)
- sha256: **d16be2bf20c97e3a9082c84dd1848a9a21ba8c68d582c1c6397d347ca80ff597**
- Determinism: render.py run twice → byte-identical (cmp clean).
- Loader: `MAKEFUN_OUTPUT_DIR=/tmp/outtest python3 main.py` delivered a
  byte-identical entry.png (sha matches), stdlib only, exit 0.

## Self-audit (audit.py, independent of the drawing code)
- Candles in hero scene: **exactly 12** (flame-colour connected
  components counted in the hero band).
- Sea ring inside map viewport (land-pixel distance to frame):
  **L 54 / R 54 / T 29 / B 28 px** — all ≥ 25 px. Whole world
  (lon −180..180, lat 84..−90), Natural Earth 50m coastlines.
- Pins: **13/13 anchors point-in-land** against data/coast.json
  (ray-casting per pin, see pins.json). Only nudge needed: Banjul
  1.0 px; all other pins land exactly on their true coordinates —
  including Beirut (0 px) and Farasan island (0 px).
- Pin discs: numbered 1–13 only, ZERO text on the map; printed key
  beside the panel. Cluster fan-out with leader lines to the true
  points; **minimum gap between disc edges +3.92 px** (no overlaps;
  tightest pair Kaniv–Beirut). Every pin↔point pairing is a single
  unambiguous leader line.
- Text fit: render-time TEXTFIT check **OK** — no headline, deck,
  strip, or ALSO line exceeds its box (one ALSO line, Chelsea, was
  shortened after an initial violation).
- Canon numbers verified present in the program: €1.79BN / €90BN
  (no €M unit error), 1,146,474 Gambia voters, 2,862,400 South Sudan,
  Ebola 12,500 / 6,166, 13:17 CST, 1961, chess 5.5-3.5, strip
  12 · 8 · 26 · ≥50 · 1,146,474 · 260. Content: 3 heroes + 12 scenes
  + 26 ALSO = 41 items; rejected claims appear only in the
  "CLAIMS NOT DRAWN AS FACT" footer line.

## Known limits
- At whole-world scale in a 330 px viewport the Africa/Middle-East
  anchors sit within ~50 px; the fan-out leader lines are long for
  Reko Diq (disc placed south-east) — pairing stays unambiguous but
  the line crosses open sea/land visually.
- Scene art is flat iconic style (same register as the family's
  previous entries); the F-16 and jet shapes are simplified profiles.
