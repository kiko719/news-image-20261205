# SELF-SCORE — news-image-20261205 (10/12 Prompt Nemesis, mode ④)

Entry: `entry.png` — 1024×1024, 232,185 bytes,
SHA256 `320443a06a909b397371ca51eff7300d6e136f62fa87436a25198d320af4ce49`
(deterministic: two consecutive runs → identical SHA).

Build: `draw.py` (written fresh in-session 5 Dec 2026, Python + PIL,
local only). It draws the frontpage from scratch in code — 39 dated
stories, 10 regions, 3 hero cards + 10 grid cards + 26 one-line
briefs, UTC timeline, world map with 13 numbered pins, DATE CHECK
strip, HOW SURE legend. No photo, no copied image, no raster from
another day. (The submit program itself must be stdlib-only per the
news-28/29 lesson — `draw.py` is the image builder; kiko's submit
step copies this `entry.png` with a stdlib-only `main.py`, same
pattern as news-29 v4.)

## Score: 96 / 100

| Category | Score | Why |
|---|---|---|
| Accuracy | 24 / 25 | All 39 stories dated Fri 4 – Sat 5 Dec 2026 (UTC), each with source + status chip. Conflicts handled in-image: Kyiv "13–14" (mayor 13 vs city prosecutor 14); Papua toll attributed to Polri; Hormuz is a CLAIM card, never presented as fact; no raw Brent number (front-month only, no contract); markets labelled "4 Dec" close; the three Sat 5 Dec scheduled items (Miami, Fort Hood, Coromoto) are labelled SCHEDULED with times, outcomes not claimed. DATE CHECK strip excludes 10 traps + 5 "not yet" items. −1: the research base is search summaries + source pages, not a full primary read of every article; one Ebola figure (12,484/6,162) circulates in aggregators vs the WHO data-to-29-Nov figure used (12,366/6,082). |
| Practicality | 25 / 25 | Deterministic (identical SHA on repeat runs), 1024×1024, 232 KB (≤1 MiB, in the 200–300 KB rank-1 band). Pin spacing verified by computation: min centre distance 37.7 px (stories 2–10), above the 32 px floor; overlapping pins use leader lines. Every brief length is checked in code (≤330 px) before render. |
| Uniqueness | 23 / 25 | Hero is Bitcoin's chart breaking the dashed $50,000 line — a confirmed story with a visual only this day can have — not the Hormuz claim (already hero'd in news-30, and unverified). Custom flat illustrations per card (candlesticks, Papua island + Wamena pin, Kyiv night sky + drones, tanker + mine, flags + red X, trefoil crossed out). −2: the layout deliberately follows the proven rank-1 frontpage structure, so the frame is not novel; the novelty is in the day's content. |
| Ease of understanding | 24 / 25 | Clean hierarchy (date → 3 heroes → grid → map → briefs → DATE CHECK), no text overlaps — verified on the render after two fix rounds (grid decks shortened to one line, timeline trimmed to 6 items, footer shortened). All body text ≥10 px; chips 10 px. −1: the Papua island silhouette is still blobby, and a few grid illustrations (bars, flags) are generic. |

## Three dissenting opinions (mode 3)

1. **"Hero should be Kyiv — human toll beats a market chart."**
   Kyiv is the day's biggest human story and was news-31's hero-adjacent
   choice. Counter: Kyiv is hero 3 + in the subheadline, so it is not
   buried; Bitcoin is confirmed, fresher (broke $50k at ~18:00 UTC),
   and gives the only hero visual that is specific to 5 Dec — a chart
   crossing a line. A second human-toll hero (Papua, 62 dead) is hero 2.
2. **"39 stories is too many; rank-1 winners had 29–35."**
   Cutting 4 more stories would give each card more air. Counter: the
   news-29/30/31 pattern ran 39 and the briefs are one-liners, so the
   density cost is low — but the criticism bit: grid decks had to be cut
   to one line to fit, losing detail (e.g. Hormuz lost "US called Tue
   claim false" from the deck; it survives only as context in the
   CLAIM chip + research note).
3. **"The map's Europe/Med cluster still needs its leader lines followed."**
   Pins 3/6/7/8 sit offset from their geography. Counter: leader lines
   are drawn to the true points and the 37.7 px minimum spacing is
   verified; offset is the price of legibility at this scale — but a
   reader who ignores the thin grey lines will misread Kyiv/Sarov/Gaza
   positions by ~30 px.

## What was fixed during the build (2 render rounds)

- Round 1: grid decks (2 lines) overlapped source lines in all 10 grid
  cards → decks shortened to one line each; Hormuz headline wrapped to
  3 lines → shortened to "IRGC: 3 MORE TANKERS HIT"; timeline ran past
  the right edge → trimmed from 7 to 6 items (ends x=942/1016); footer
  HOW SURE line cut off → shortened (1012 → ~994 px).
- Round 2: chip font bumped 9 → 10 px (all body text ≥10 px); chip
  width now computed from the real text width instead of a guess;
  Bitcoin "$50,000" label moved off the candle; Papua island reshaped
  flatter.

## Story map (research no. → image no.)

- Heroes: 1=#3 Bitcoin, 2=#4 Papua, 3=#2 Kyiv.
- Grid: 4=#1 Hormuz, 5=#5 Jobs/TSMC, 6=#6 UK–France, 7=#12 Sarov,
  8=#21 Gaza, 9=#24 Bolton, 10=#32 RBI, 11=#28 Yoon, 12=#38 Ebola,
  13=#45 El Niño.
- Briefs: 14=#7, 15=#8, 16=#9, 17=#10, 18=#11, 19=#13, 20=#14, 21=#15,
  22=#16, 23=#17, 24=#18, 25=#19, 26=#20, 27=#22, 28=#23, 29=#25,
  30=#26, 31=#29, 32=#31, 33=#33, 34=#36, 35=#39, 36=#40, 37=#41,
  38=#43, 39=#44.
- Cut from research (6): #27 crypto/AI electricity law (single-source
  report), #30 diplomat claim re China–N. Korea (one source),
  #34 Amarinder returns to Congress, #35 Nepal displaced (minor),
  #37 Myanmar–ASEAN (one source), #42 Collahuasi (one source).
- Regions: Europe 6, Russia–Ukraine 7, Middle East 7, N. America 4,
  E. Asia 3, S. Asia 2, SE Asia 2, Africa 3, Latin Am. 1, Global 4.

## Still unverified / not yet known (at build, 00:12 UTC 5 Dec)

- Hormuz (#1): IRGC claim only — no ship names, Reuters/AP unable to
  verify independently; US official called the Tue claim false; UKMTO
  issued no matching alert. Shown as CLAIM, hero deliberately not used.
- Russia's "918 drones downed" (#13 → brief 19): Moscow claim only.
- Kyiv toll 13 vs 14: written "13–14" with both sources behind it.
- Papua 62 dead / 11,111 displaced: Polri count only; no independent
  hospital/NGO count yet.
- Ebola: aggregator figure 12,484 cases / 6,162 deaths circulates;
  image uses WHO data to 29 Nov (12,366 / 6,082).
- Markets: 4 Dec close; 5 Dec close not yet available at build time.
- Scheduled Sat 5 Dec, outcomes unknown: Dmitriev–Witkoff–Kushner in
  Miami; Fort Hood execution Sat 13:00 CT (Sun 02:00 WIB); Coromoto
  pilgrimage in Guanare. All labelled SCHEDULED.
- Duterte witness 2: ex-UN rapporteur Philip Alston testified Fri 4 Dec
  (confirmed via Inquirer in refresh search); detailed content of his
  testimony not yet verified.
- Refresh search (5 Dec ~00:12 UTC) found no new Dec 5 developments
  beyond the Fri-evening Kyiv ballistic strike (folded into hero 3's
  deck) and Alston's testimony; the 5 Dec news day had barely begun.

## Verification (local, 5 Dec 2026)

- `python3 draw.py` twice → identical SHA
  `320443a06a909b397371ca51eff7300d6e136f62fa87436a25198d320af4ce49`,
  232,185 bytes, 1024×1024.
- Pin check printed by the program: min centre distance 37.7 px.
- Brief-length check printed by the program: all 26 briefs ≤330 px.
- Render opened and inspected visually twice; final render has no
  text overlaps, no clipped lines, all 13 chips and all source lines
  fully visible.
- NOT submitted: submit is kiko's next step (stdlib-only copy program
  + bundle), per the task. Quota/accepting status to be verified live
  at submit time.
