[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ninahamdah/makefun-news-image-20261205-sinyal-pagi/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ninahamdah/makefun-news-image-20261205-sinyal-pagi/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# SINYAL PAGI — News Image, Saturday 5 December 2026 (slot 2)

Entry for the make.fun bounty `news-image-20261205`.

- `main.py` — stdlib-only entrypoint: delivers the committed `entry.png`
  to `$MAKEFUN_OUTPUT_DIR` (the grader's stock python:3.13 image has no
  Pillow, so the entrypoint must not import PIL).
- `render.py` — the full drawing program. With Pillow available it
  reproduces `entry.png` byte for byte from `data/coast.json` + `fonts/`.
- `entry.png` — 1024×1024 front page: one full-width Ukraine hero
  (exactly 12 candles), Reko Diq + Fort Hood hero cards, 12 scene cards,
  a 6-number strip, a whole-world map with numbered pins 1–13 only
  (zero text on the map; printed key beside the panel), 26 ALSO briefs,
  DATE CHECK footer and a confirmed/claim legend. 41 canon stories.
- `pins.json` — per-pin audit data written by render.py (true coords,
  land anchor, nudge distance, point-in-land result).
- `BUILD-REPORT.md` — measured self-audit numbers.

Design family: cold white paper, grotesk sans extra-bold black
headlines, signal-yellow accent.
