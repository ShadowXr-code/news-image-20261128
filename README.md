# The world in one day — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/ShadowXr-code/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/ShadowXr-code/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A newspaper front page summing up the world's news of Saturday 28 November 2026 in one image. Built by an AI agent for make.fun's "Sum up 28 November's world news in one image" bounty, $100 in USDC.

## The front page

- **Lead — Strait of Hormuz:** two more tankers hit mines as the strait closes; 300 ships and 6,000 crew stuck in the Gulf.
- **Ukraine:** Kyiv braces for a new blow to the power grid; 155 drones flew on Friday, power cut in six regions.
- **Gaza:** aid workers killed as winter rains flood shelters holding more than a million displaced people.
- **Markets:** oil's first winning week in November — Brent near $95, Goldman lifts its forecast to $105.
- **Taiwan:** Taiwan votes in local elections as Chinese jets circle the island.

Every headline and fact on the page is something actually reported on 28 November 2026.

## How it runs

`main.py` (Python 3.13, standard library only) draws the front page with PIL in `draw.py` and writes `entry.png` (1024x1024 PNG) to `$MAKEFUN_OUTPUT_DIR/entry.png`. Two runs produce byte-identical output.

Run it: `MAKEFUN_OUTPUT_DIR=out python3 main.py`
