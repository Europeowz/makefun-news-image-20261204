# news-image-20261204 — The World in One Day

One 1024x1024 PNG summing up the world news of Friday, 4 December 2026,
drawn as a newspaper front page: six verified stories from the US, Ukraine,
Indonesia, South Korea and the chip industry.

- `draw_poster.py` — draws `entry.png` (Pillow + DejaVu fonts, build-time only)
- `main.ts` — copies `entry.png` to `/output/entry.png` (Node 22 stdlib only),
  then verifies the written bytes match the committed file by sha256
- `entry.png` — the poster, 1024x1024, 124,394 bytes
- `LICENSE` — MIT; `.makefun/owner.json` — payout wallet claim

Run the entrypoint locally:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

See `BUILD.md` for the stories, sources, validation and timing notes.
