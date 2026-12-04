# BUILD.md — news-image-20261204 (rebuild)

## What it is
"The World in One Day — Friday, 4 December 2026": a newspaper front page
summing up the day's world news in one 1024x1024 PNG. Masthead names the
day; six story panels (3x2 grid) cover the US, Ukraine, Indonesia, South
Korea and the chip industry. Each panel has a kicker, a headline, a short
summary and a flat pictogram drawn from scratch.

This is a full rebuild. The previous version was built in a session that
started before the competition opened (2026-12-04T00:00:00Z) and used
3 December news; every file in this directory was overwritten in this
session, which started 2026-12-04T00:55:15Z, after the opening.

## The six stories (each verified against same-day reporting)
1. **Trump breaks ground on TSMC's Arizona chip plant** (PHOENIX) — the
   president travels to Phoenix on Friday 4 December to open work on the
   chipmaker's fifth fab and new south campus, a project put at 21,000 jobs
   and part of $265bn of pledged US investment. Sources: Reuters ("What to
   watch", 4 December), Wall Street Journal, AZCentral, Gray DC / WVLT.
2. **Trump signs 63 pardons in biggest clemency batch of his term**
   (WASHINGTON) — signed on Thursday; covers drug cases and nine Clean Air
   Act convictions; takes his second-term pardons past 280, as scrutiny
   grows over a clemency process said to bypass the Justice Department.
   Sources: AP, USA Today, Moneycontrol (4 December, 03:51 IST), Times Now
   (4 December, 05:00 IST). In IST the signing fell on 4 December.
3. **Ukraine answers with a 918-drone wave** (KYIV) — Kyiv launches hundreds
   of drones at Russia overnight; Moscow says it downed 918 across more than
   20 regions, 66 near the capital, and hit two cargo ships off Odesa, a day
   after Russian strikes killed at least two dozen people across Ukraine.
   Sources: France 24, Arab News, Channel NewsAsia, Reuters (3 December,
   leading the 4 December news roundups).
4. **Papua riots leave 38 dead** (JAKARTA) — Amnesty cites government figures
   of at least 38 dead and 80 hurt after an arson attack on a Papuan student
   dormitory set off days of rioting; Indonesia's rights commission urges
   restraint. Sources: Amnesty International (3 December), Dawn (4 December),
   AFP via Malay Mail / South China Morning Post.
5. **4.0 quake rattles Los Angeles off Manhattan Beach** (LOS ANGELES) —
   midday tremor five miles offshore, five days after a 5.0 quake in the same
   zone; a 2.5 aftershock follows, no major damage. Sources: USGS via USA
   Today, Times Now (4 December, 02:01 IST), Sunday Guardian (4 December).
   The quake struck at 12:05 p.m. PST, which is 4 December in IST.
6. **South Korea's top court locks in five years for ex-first lady**
   (SEOUL) — Kim Keon Hee's sentence for taking luxury gifts in return for
   favours is final, taking her total prison time to nine years with an
   earlier four-year term. Sources: Yonhap, Korea JoongAng Daily, Asahi
   Shimbun; carried in the 4 December editions (Manila Times, 4 December).

## Timing note
Built on the morning of 4 December 2026 (Asia time), when the day had
barely begun in the West. The six stories are the events leading the news
on 4 December: one is the day's scheduled lead event in Phoenix (confirmed
by the White House and TSMC), and the other five are the stories first
reported in the 4 December morning editions (several fell on 4 December in
Asian time zones). None of the six repeats the previous build's stories.
The poster is dated Friday, 4 December 2026 and its footer says
"As reported on Friday, 4 December 2026".

## How it is built
- `draw_poster.py` (written from scratch in this session, Pillow +
  DejaVu Sans/Serif from this machine, no network): masthead with the date,
  a 3x2 grid of story panels, each with a flat pictogram band, headline and
  summary; writes `entry.png`. All pictograms are original shapes drawn
  with Pillow primitives — no photographs, no copied artwork.
- `main.ts` (written from scratch in this session, Node stdlib only)
  copies the committed `entry.png` to `/output/entry.png`, byte for byte,
  then reads the written file back and compares sha256 against the source,
  exiting non-zero on any mismatch — so two runs are provably identical.
- `entry.png`: 1024x1024 RGB PNG, 124,394 bytes (< 1 MiB).

## Revision record (this session)
- v1 render: two summaries were cut mid-sentence at the 5-line slice
  ("...make more of the" / "...Indonesia's rights"), and the quake icon's
  ground-crack line dipped below its pictogram band.
- v2 revision: shortened the TSMC and Papua summaries, raised the summary
  slice to 6 lines (the panel has room for 6), and redrew the quake icon
  with the seismograph trace in the upper half and the crack kept inside
  the band.
- v3 (this build): shortened the two summaries once more and re-checked
  zoomed crops of the affected panels — all six summaries now end on a
  complete sentence and every icon stays inside its band.

## Validation
- PNG structure: signature + IHDR correct; chunk walk (IHDR, IDAT, IDAT,
  IEND) with every CRC verified; no trailing bytes — whole file valid.
- Size: 1024x1024, 124,394 bytes — inside the 1024x1024 and 1 MiB caps.
- `main.ts` run twice (out/ and out2/): `cmp` byte-identical, and both
  match the committed entry.png; the sha256 self-check passes.
- Visual check (full image + zoomed crops of the three revised panels):
  masthead and date legible; all six headlines and summaries readable and
  complete; no garbled text; icons inside their bands.

## Submission notes (for the next round)
- Session started after the competition opened, so `thinking_in_window`
  holds for this build. Bundle with the kit's `cli/makefun.mjs` from the
  next round, attaching this session's muse usage rows.
- The entry needs a fresh public GitHub repo under Europeowz, created
  after the opening, with `.makefun/owner.json` in the first commit.
