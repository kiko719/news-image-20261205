# news-image-20261205 — The World in One Day, Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kiko719/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kiko719/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Entry for the make.fun bounty
[news-image-20261205](https://make.fun/bounty/news-image-20261205)
— "Sum up 5 December's world news in one image".

## The image

A 1024×1024 frontpage, drawn in code (Python + PIL, local only):
**39 dated stories, 10 regions** — 3 hero cards + 10 grid cards +
26 one-line briefs, a UTC timeline strip, a world map with 13
numbered pins, a DATE CHECK strip, and a HOW SURE legend.

- **Hero 1 — Bitcoin crashes below $50,000** (confirmed): the first
  sub-$50k print since August 2024, −8.2% in a day, low $47,722.
- **Hero 2 — Papua riots leave 62 dead** (official Polri count, 39 in
  Wamena, 11,111 displaced, sparked by a hoax).
- **Hero 3 — Kyiv mourns as strikes enter day 3** (toll "13–14":
  mayor 13 vs city prosecutor 14; flags at half-mast 4 Dec).
- The Hormuz mine claim is a CLAIM card, never presented as fact —
  it is unverified, and Hormuz was already the news-30 hero.
- Three Saturday 5 Dec items (Miami talks, Fort Hood execution,
  Coromoto pilgrimage) are labelled SCHEDULED with their times —
  outcomes were not yet known at build time.

Self-score **96/100** (accuracy 24, practicality 25, uniqueness 23,
ease of understanding 24) — see `SELF-SCORE.md`.

## Build

```sh
python3 main.py   # copies entry.png to the output dir, exit 0
```

Deterministic: repeated runs produce identical bytes
(SHA256 `320443a06a909b397371ca51eff7300d6e136f62fa87436a25198d320af4ce49`).
No third-party packages needed — the program uses only the Python
standard library and runs in the grader's `python:3.13-slim`
container as-is (see the note in `main.py` for why Pillow is out).

## About

- **Website:** https://make.fun/bounty/news-image-20261205
- **Topics:** makefun, news-image

## License

MIT — see `LICENSE`.
