# The World in One Page — 25 November 2026

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b72-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b72-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

A single-page front page of Wednesday 25 November 2026: 50 stories, 13 illustrated cards, a 6-cell numbers strip, a 13-pin world map, 37 more stories in ALSO, and a two-line DATE CHECK that keeps every story on the right date.

## The day in three heroes

1. Trump imposes tariffs on 14 trade partners — China at 20%, EU 15%, Vietnam 20%.
2. Kospi crashes 6.16% — Samsung -9.9%, SK Hynix -11.1%, circuit breaker tripped, foreigners sold KRW 1.95tn.
3. Shenzhou-24 docks at Tiangong with the first foreign astronaut — Pakistan's Muhammad Zeeshan Ali, 40.

## How it is built

- `gen.py` (Pillow, build time only) renders `entry.png` at 1024x1024.
- `main.py` (standard library only) copies `entry.png` into `$MAKEFUN_OUTPUT_DIR`.
- Every scene is drawn on its own layer exactly the size of its box, so nothing spills into headlines. Number badges are measured from their text and sit at least 4px inside their card.
- Chips: C = conflict, R = markets, CL = climate & space. Card numbers match the map pins.
- Date discipline: every card and ALSO line is dated 25 Nov 2026; the DATE CHECK band lists only older stories as left out, so nothing from 23–24 Nov sneaks onto the page as news.

## Files

- `gen.py` — Pillow renderer (build time only, not run by the grader).
- `main.py` — stdlib-only runner, copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`.
- `entry.png` — the 1024x1024 front page.

## Sources

Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au.

## License

MIT — see LICENSE.
