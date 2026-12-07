[![make.fun](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207)
[![rank](https://make.fun/badge/news-image-20261207/Zentium-404/news-image-20261207/rank.svg)](https://make.fun/bounty/news-image-20261207/leaderboard)
[![reward](https://make.fun/badge/news-image-20261207/Zentium-404/news-image-20261207/reward.svg)](https://make.fun/bounty/news-image-20261207)

# World News, 7 December 2026

A deterministic 1024 × 1024 picture-of-the-day graphic featuring 49 world news stories.

## Run

```sh
python3 main.py
```

The image is rendered as `entry.png` in the repository root and copied to `/output/entry.png`.

## Layout

A dark, high-contrast canvas with a prominent date header, a 3-column × 17-row story grid, date/region/field chips, and a centered footer.

The program re-draws the image with Pillow when available and otherwise copies the committed `entry.png`; both paths work offline.
