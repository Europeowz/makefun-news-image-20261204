# makefun-news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Europeowz/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Europeowz/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World in One Day — Friday, 4 December 2026

One 1024x1024 PNG summing up the world news of Friday, 4 December 2026,
drawn as a newspaper front page: six verified stories from the US, Ukraine,
Indonesia, South Korea and the chip industry.

- `draw_poster.py` — draws `entry.png` (Pillow + DejaVu fonts, build-time only)
- `main.ts` — copies `entry.png` to `/output/entry.png` (Node 22 stdlib only),
  then verifies the written bytes match the committed file by sha256
- `entry.png` — the poster, 1024x1024, 124,394 bytes
- `LICENSE` — MIT; `.makefun/owner.json` — payout wallet claim

## Run it

```sh
python3 draw_poster.py   # draws entry.png (1024x1024)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

See `BUILD.md` for the stories, sources, validation and timing notes.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ghde83b6&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
