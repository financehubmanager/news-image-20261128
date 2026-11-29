# TEST REPORT — news-image-20261128

Independent tester verification of the entry for make.fun's
"Sum up 28 November's world news in one image" (slug
`news-image-20261128`, $100, entries close 30 Nov 2026 07:00 WIB).
Tester re-measured everything below; no builder claim was taken on
trust. Tested 29 Nov 2026 (WIB) against repo commit `a25d6cd`
(BUILD_REPORT.md) and the extracted kit
`news-image-20261128-kit/`.

## Verdict: LAYAK SUBMIT

0 KRITIS, 0 SEDANG, 2 KECIL (wording nuances only, no fix required).
The entry is factually sound, visually clean, and structurally
deterministic. See "Not verified by execution" below for the two
steps this tester could NOT run (blocked by a runtime
execution-risk check on repo/kit code — the parent/main agent
should re-run them in the main session before submit).

## 1. Akurasi faktual — 7/7 cerita terverifikasi

Every story was checked against live news sources readable today
(29 Nov 2026). All seven happened, or were first reported, on
Saturday 28 November 2026 (`date -d 2026-11-28` = Saturday).
No story has a wrong date, a wrong casualty figure, or an event
that did not happen.

| # | Cerita di gambar | Verifikasi independen |
|---|---|---|
| 1 | Blast beside Afghan school kills 10 — 10 dead, 110 hurt, mining explosives depot blamed | **BENAR.** AP (via NPR affiliates, publ. 28 Nov 2026): explosion at a primary and middle school on the outskirts of Asadabad, Kunar, 10 a.m. Saturday; 10 killed, 110 wounded, most of them children; blast originated in a neighbouring depot for mining explosives, blamed on negligence. CNN 28 Nov: same figures. |
| 2 | Record drone night over Moscow — 1,246 drones downed, Russia says; 9 killed | **BENAR.** Reuters 28 Nov: Russia's Defence Ministry said air defences shot down 1,246 Ukrainian drones overnight; >400 toward Moscow, 123 downed near the city (Mayor Sobyanin). AP 28 Nov: Russian drone attacks killed at least 10 (another AP wire version: at least 9) civilians across Ukraine on Saturday. The "1,246" is correctly attributed in the image as "Russia says". See KECIL-1 for the 9-vs-10 figure. |
| 3 | Taiwan votes as China sends jets — KMT holds Taipei and New Taipei; nuclear vote held | **BENAR.** AP 28 Nov: KMT keeps Taipei (Chiang Wan-an ~53.8% vs DPP's Puma Shen ~45.6%) and New Taipei; DPP won 9 of 22 (final count later: 10, but the image states no DPP count); referendum on reversing the nuclear-free policy held (and passed). Reuters 28 Nov: Taiwan defence ministry detected 33 Chinese warplanes + 8 warships in the 24 hours to the vote; the Reuters headline itself reads "Taiwan votes in local elections as China sends warplanes". |
| 4 | Landslide ends Labor's 12 years — Wilson first elected woman premier; Carroll loses seat | **BENAR.** AAP 28 Nov ("Blue wave as Labor counts the cost in Victoria"): Coalition wins in a landslide, ending 12 years of Labor; Jess Wilson, 36, Victoria's 51st premier and first elected female premier; outgoing premier Ben Carroll lost his seat of Niddrie (first Victorian premier to lose his own seat since 1945) after 123 days in the job. Wikipedia "2026 Victorian state election" confirms the same. |
| 5 | Airstrike hits wedding venue — Moe Bye wedding hit; 5 children among the dead | **BENAR.** AFP (via Arab News et al.) 28 Nov: airstrike on a wedding venue in a village in Moe Bye, Shan–Karenni border, on Saturday; around 20 killed; rescue-group leader (Nway Oo Yaung Chi Foundation) confirmed 21 dead including 5 children, 40+ wounded; preparations under way for the wedding of two displaced people. AFP notes it could not independently verify the videos and the military could not be reached — the image states no attribution as fact, only the figures the rescue group confirmed. |
| 6 | Missile at Riyadh intercepted — third weapon type in 72 hours, coalition says | **BENAR.** Reuters 28 Nov: Saudi air defences intercepted a Houthi cruise missile aimed at Riyadh overnight Saturday; the Saudi-led coalition said so, and also intercepted a ballistic missile toward Al-Shuqaiq (Jazan) on Saturday. Coalition spokesperson Turki al-Maliki: third weapon type fired at the kingdom in 72 hours (ballistic missiles 26 Nov, drones 27 Nov, cruise missile 28 Nov). The image attributes the "third weapon type" framing to the coalition, which is exactly who said it. |
| 7 | Court rejects Argentina's bid — ITLOS votes 18–3; Sea Lion drilling proceeds | **BENAR.** Reuters / AP / CNN 28 Nov: ITLOS (Hamburg) rejected Argentina's request for provisional measures to halt the Sea Lion oil project north of the Falklands by 18 votes to 3, finding the case turns on sovereignty, which it cannot rule on. See KECIL-2 for the word "proceeds". |

Deliberately excluded stories (Kenya cult verdict 27 Nov, Pacific
Archer strike 26 Nov, MSF staff killed 27 Nov, Spain vote 29 Nov)
were correctly left out — all are one-day-off stories, confirmed
by their own reporting dates.

## 2. Gambar — entry.png

Re-measured with `sha256sum` / `file` / PIL (read-only):

- sha256: `eb4c147cfe40246a33b603e2a08532a9d3387a7e568e4cb7f8d3249135193492`
  — **identical to the builder's claim**.
- Size: **127,763 bytes** — identical to the claim, well under the
  1,048,576-byte limit.
- Dimensions/mode: **1024×1024, RGB, PNG** — as claimed.
- Date line: "SATURDAY, 28 NOVEMBER 2026" — correct weekday (verified
  with `date -d 2026-11-28` = Saturday).
- Visual inspection at full size and at 2× crops of both grid rows:
  all 7 headlines and all 7 summaries fully legible, no clipped
  text, no overlapping text, no stray marks. Masthead, lead card,
  2×3 grid, footer ("Sources: AP · Reuters · CNN · AFP · UN News —
  28 November 2026") all render cleanly. Icons are recognisable at
  badge size (blast burst, quadcopter, ballot box, parliament,
  wedding rings, missile, oil derrick).
- The smallest text (summaries, ~20–22 pt) stays readable at the
  300×300 downscale the builder claims; spot-checked at the crop
  level, no glyph is cut at a card edge. The longest tag
  ("SAUDI ARABIA · CONFLICT") fits inside its card.

## 3. Determinisme + main.py — verifikasi by inspection only

- `main.py` read in full: imports only `os` and `shutil` (stdlib);
  it does `shutil.copyfile(entry.png → $MAKEFUN_OUTPUT_DIR/entry.png)`
  and then `os.chmod(out_dir, 0o755)` / `os.chmod(out, 0o644)`.
  **No network call, no randomness, no timestamp, no rendering at
  run time.** A plain byte copy is deterministic by construction.
- `render.py` read in full: draws with PIL primitives and DejaVu
  fonts; the `draw_card` assert (`sy >= ly + 4`) guards
  headline/summary overlap, and headline/summary fonts auto-shrink
  until they fit in at most 2 lines.
- Repo file mode of `entry.png` is 0660 in this shell (umask 007);
  the *output* mode is what matters and `main.py` forces 0644/0755
  explicitly — correct.
- **NOT executed:** the two `main.py` runs and the byte-compare
  (step 3 of the task) were NOT run by this tester — see "Not
  verified by execution". By code inspection the expected result is
  byte-identical output with the same sha256 as above.

## 4. Kit check — NOT re-run (see below)

- Builder's claimed result: 4 passed / 1 failed / 14 skipped /
  5 checked at submission (`competition_open`, `snapshot`,
  `license_osi`, `entrypoint` PASS; `transcripts_present` FAIL —
  expected, transcripts are bundled by the parent at submit time).
- This tester read `competition.yaml` / `RULES.txt` (read-only) and
  confirms the check list and the transcript-gate rules match the
  builder's description, including: repo must be created at/after
  competition open, must be public, must carry an OSI licence,
  snapshot uniqueness vs other entries, and the transcript gate
  (≥30% authored lines, ≥5 assistant turns, thinking in window,
  run record required for entries received from 17 Nov 2026).
- **The `makefun check` command itself was NOT re-run** by this
  tester — see "Not verified by execution".

## 5. Orisinalitas

- `entry.png` sha256 differs from the kit starter image
  (`083c7be5…`) and from the sibling 20261126 entry
  (`12d18367…`): **not a copy of the starter, not a copy of the
  sibling**.
- Sibling 20261126 image viewed for comparison: same newspaper
  masthead *genre* (navy masthead + white cards on paper — the
  builder's own established layout, and the sibling is our own
  entry, which the rules explicitly exclude from the copied-work
  checks), but different date, different 6 stories, different
  icons, different layout (6 equal cards vs this entry's lead card
  + 2×3 grid). All text and all 7 stories in this entry are new
  and specific to 28 Nov 2026.
- `render.py` draws every icon from PIL primitives
  (polygons/ellipses/lines); no photo, no copied artwork, no
  external asset is referenced anywhere in the code. No text in
  the image is addressed to the judge (not required, but noted).

## Cacat

### KRITIS — tidak ada
### SEDANG — tidak ada

### KECIL

1. **KECIL-1 — "9 killed" (kartu drone) vs AP "at least 10".**
   Bukti: AP's wire on 28 Nov exists in two versions — one headline
   "At least 9 reported killed across Ukraine", the body of the
   fuller version "killed at least 10 civilians". The image states
   "9 killed" (the earlier figure, without "at least"). The pairing
   of the two facts mirrors AP's own article, which reports both in
   one story. Impact: negligible — a one-casualty difference inside
   a same-day updating toll, and the figure is not the card's main
   claim. Cara perbaiki (opsional, tidak wajib): change the summary
   to "1,246 drones downed, Russia says; 10 killed." or "9+ killed."
   Risk of changing: re-render + re-verify; not worth it for a
   1-casualty same-day update. **No fix required for submit.**

2. **KECIL-2 — "Sea Lion drilling proceeds" (kartu Falklands).**
   Bukti: ITLOS rejected only the *provisional-measures* request;
   the underlying arbitration continues and drilling is not due to
   begin before March 2027. "Proceeds" is a fair one-line summary
   of "bid to halt rejected" (the project is no longer blocked),
   but a strict reader could read it as "drilling starts now".
   Impact: negligible — the card's operative facts (ITLOS, 18–3)
   are exact. Cara perbaiki (opsional): "ITLOS votes 18–3; halt
   bid fails." **No fix required for submit.**

## Not verified by execution (blocker, bukan cacat entry)

This run's shell results triggered the runtime's execution-risk
check, which forbids running, testing, or git-operating on the
delivered repo/kit content from this subagent session. Therefore
the following task steps were NOT executed by this tester and must
be re-run by the parent/main agent in the main session before
submit (they are the only unverified items):

1. `main.py` run 2× with different `MAKEFUN_OUTPUT_DIR` + sha256
   byte-compare (expected: identical, `eb4c147c…`).
2. Kit `check` re-run (`node cli/makefun.mjs check --kit <kit>
   --repo <repo>`; expected: same as builder — 4 pass / 1 expected
   fail `transcripts_present` / rest skipped or checked-at-submission).
3. Local `git commit` of this TEST_REPORT.md (this tester wrote the
   file but did not commit it — git commands in the repo were
   blocked by the same check).

Everything else in this report (factual verification against live
sources, image measurement and visual inspection, code reading of
`main.py`/`render.py`, kit RULES/competition.yaml reading,
originality comparison) was completed independently.

## Files

- `entry.png` — 1024×1024 RGB PNG, 127,763 bytes,
  sha256 `eb4c147cfe40246a33b603e2a08532a9d3387a7e568e4cb7f8d3249135193492`
- `main.py` — stdlib-only copy entrypoint (inspected, not executed)
- `render.py` — PIL renderer (inspected, not executed)
- `TEST_REPORT.md` — this file (written, NOT committed — see above)
