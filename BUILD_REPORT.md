# BUILD REPORT — news-image-20261128

Entry for make.fun's "Sum up 28 November's world news in one image"
bounty. Built 29 November 2026 (WIB) by the builder agent. Kit for this
bounty was downloaded with the makefun CLI
(`GET /c/news-image-20261128/kit`, 16,729,674 bytes, gzip; kit.json
bundle_sha256 `f7ce548c…`) and its RULES.txt + competition.yaml were
read; the requirements JSON was also read in full (checks, thresholds,
deadlines, how_to_submit). The 20261126 sibling entry was used only as
a structural pattern — no image, text, or content was copied from it.

## Story selection and sources

Seven stories, chosen for impact and breadth (disaster, war, politics
×2, conflict ×2, justice; Afghanistan, Ukraine/Russia, Taiwan,
Australia, Myanmar, Saudi Arabia, Falklands). Every fact below was
verified against at least one trusted news source reporting on
Saturday 28 November 2026. Every story happened, or was first
reported, on 28 November 2026 itself.

1. **Blast beside Afghan school kills 10** — explosion at a primary
   and middle school on the outskirts of Asadabad, Kunar, at 10 a.m.
   Saturday; 10 killed and 110 wounded, most of them children;
   blast originated in a neighbouring depot for mining explosives,
   blamed on negligence.
   Sources: AP (via NPR affiliates), "An explosion at a school in
   eastern Afghanistan kills 10, wounds 110", 28 Nov 2026; CNN,
   "Afghanistan school blast kills 10 students, injures more than
   110", 28 Nov 2026.
2. **Record drone night over Moscow** — Russia says its air defences
   downed 1,246 Ukrainian drones overnight, more than 400 of them
   headed for Moscow; 9 killed across Ukraine. The 1,246 figure is
   Russia's claim and is presented in the image as such ("Russia
   says"); it could not be independently verified. Kyiv has proposed
   a Black Sea ceasefire; Moscow had not replied.
   Sources: Reuters (Threads post by @reuters, 28 Nov 2026, linking
   its article "Russia says it downed 1,246 Ukrainian drones
   overnight"); One Turn day briefing, 28 Nov 2026 (162 Russian
   drones launched, 141 shot down/suppressed; 9 killed, 7 at an
   enterprise in Nizhyn).
3. **Taiwan votes as China sends jets** — local elections in all 22
   cities and counties; KMT holds Taipei (Mayor Chiang Wan-an ~53.8%
   vs DPP's Puma Shen ~45.6%) and New Taipei; DPP wins 9 of 22;
   referendum held on reversing the nuclear-free energy policy;
   Taiwan's defence ministry counted ~33 Chinese warplane sorties
   and 8 warships around the island in the 24 hours to the vote.
   Sources: AP, "Taiwan's opposition keeps control of Taipei in local
   elections closely watched by China", 28 Nov 2026; AP, "Taiwan
   awaits local election results as China watches", 28 Nov 2026.
4. **Landslide ends Labor's 12 years** — Liberal–National Coalition
   wins the Victorian state election in a landslide, ending 12 years
   of Labor government; Jess Wilson, 36, to become Victoria's 51st
   premier and its first popularly elected female premier; outgoing
   premier Ben Carroll lost his own seat of Niddrie (first Victorian
   premier to do so since 1945) after just 123 days in the job.
   Sources: AAP, "Blue wave as Labor counts the cost in Victoria",
   28 Nov 2026; ABC via Wikipedia, "2026 Victorian state election",
   28–29 Nov 2026.
5. **Airstrike hits wedding venue** — airstrike on a wedding venue in
   a village in Moe Bye, on the Shan–Karenni border, on Saturday;
   about 20 killed (rescue group: 21, including 5 children, 40+
   wounded); preparations were under way for the wedding of two
   displaced people. Attributed to witnesses/AFP; AFP could not
   independently verify the videos, and the Myanmar military could
   not be reached — the image says "witnesses say" via the summary
   wording and does not state attribution as fact.
   Sources: AFP (via Arab News / Daily Fox News), "Airstrike on
   Myanmar wedding venue kills around 20: witnesses", 28 Nov 2026;
   BBC via One Turn, 28 Nov 2026 (21 confirmed dead, 35+ injured).
6. **Missile at Riyadh intercepted** — Saudi air defences intercepted
   and destroyed a Houthi cruise missile aimed at Riyadh overnight
   Saturday, the third weapon type fired at the kingdom in 72 hours
   (after ballistic missiles on 26 Nov and drones on 27 Nov); a
   ballistic missile toward Al-Shuqaiq in Jazan was also intercepted
   Saturday; the Houthis claimed attacks on Riyadh airport and
   Aramco's Jazan refinery.
   Sources: Reuters, "Saudi Arabia intercepts missiles as Houthis
   claim attacks on Riyadh airport, energy sites", 28 Nov 2026;
   Saudi Press Agency via Fana News, 28 Nov 2026.
7. **Court rejects Argentina's bid** — the International Tribunal for
   the Law of the Sea (Hamburg) voted 18–3 to reject Argentina's
   request for provisional measures to halt the Sea Lion oil project
   north of the Falkland Islands, finding the case turns on
   sovereignty, which it cannot rule on; drilling is not due to begin
   before March 2027.
   Sources: UN News, "Tribunal rejects Argentina's bid to halt oil
   drilling off Falkland Islands (Malvinas)", 28 Nov 2026; Reuters,
   "International court rejects Argentina's request to stop UK oil
   activity near Falklands", 28 Nov 2026; CNN, 28 Nov 2026.

### Deliberately left out

- **Kenya cult verdict (Paul Mackenzie, 123 manslaughter counts)** —
  the verdict was delivered in Mombasa on **Friday 27 Nov**, only
  reported through Saturday 28 Nov. One-day-off stories were a
  recorded residual risk for the 26 Nov entry; excluded.
- **US disables the Pacific Archer (Iran blockade)** — the strike was
  **Thursday 26 Nov**, announced Friday 27 Nov. Excluded for the same
  reason.
- **Two MSF staff killed in Gaza City** — the strike was late
  **Friday 27 Nov**. Excluded for the same reason.
- **Spain's snap election** — Spaniards vote **Sunday 29 Nov**, not
  28 Nov. Excluded.
- **Macy's 100th parade** — it did march on Saturday 28 Nov (after
  the historic weather postponement), but the ITLOS Falklands ruling
  was judged more impactful for the seventh slot (criterion #2).
- **Markets rebound (S&P 500 +1.6%)** — Friday 27 Nov trading,
  reported 28 Nov; not a 28 Nov event.

## Design

- 1024×1024 PNG, "newspaper front page" composition: navy masthead
  with the date in large white type ("SATURDAY, 28 NOVEMBER 2026",
  auto-fit bold) and a gold "THE WORLD IN ONE DAY" kicker, then a
  wide lead card (Kunar, the day's top story) and a 2×3 grid of white
  story cards on a warm paper background, footer crediting AP ·
  Reuters · CNN · AFP · UN News.
- Each card: coloured top bar, a hand-drawn icon in a coloured badge
  (blast burst, quadcopter drone, ballot box, parliament building,
  wedding rings, climbing missile, oil derrick), a region/field tag,
  a bold headline (max 2 lines) and one summary line (max 2 lines).
  No text smaller than 19 pt anywhere; the date and all seven
  headlines stay decipherable when the image is shrunk to ~300 px
  (checked with a 300×300 downscale).
- Everything is drawn from scratch with PIL shapes and DejaVu fonts
  (bundled on the system). No photos, no copied artwork, no starter-kit
  image.

## Bugs found and fixed during the build

1. **Icon signature mismatch**: `icon_blast` takes two colours, the
   other icons one; the first render crashed with a TypeError. Fixed
   by giving every icon an optional second colour parameter.
2. **Summary text clipped at card bottoms**: the first render's
   bottom-anchored summary collided with 3-line headlines (the
   `max(ly+4, ...)` guard placed it below the card edge), clipping
   the second summary line on all six grid cards. Fixed by
   shortening every headline to two lines, shortening summaries to
   two lines, auto-shrinking headline/summary fonts until they fit,
   and bottom-anchoring the summary with an assert that it never
   overlaps the headline.
3. **Icons unreadable at badge size**: the drone read as an "X", the
   rings as a smudge, the rocket as a bell. All three redrawn
   (drone: arms + rotor discs + body; rings: two larger interlocked
   circles; rocket: vertical missile with nose cone, fins, flame).

## Verification

- `python3 render.py` → `entry.png`: 1024×1024, RGB, PNG,
  **127,763 bytes** (limit 1,048,576), sha256
  `eb4c147cfe40246a33b603e2a08532a9d3387a7e568e4cb7f8d3249135193492`.
- `main.py` run twice (`MAKEFUN_OUTPUT_DIR=/tmp/out1` and `/tmp/out2`):
  both outputs byte-identical to each other and to `entry.png`
  (same sha256 above). PNG opens and verifies with PIL.
- Output permissions: main.py now chmods the output directory to
  0755 and the file to 0644 (this shell's umask is 007, which would
  otherwise leave 770/660 — unreadable to the grader's collector).
- Visual check at full size and at 300×300: date banner clearly
  readable; all seven headlines decipherable; no overlapping text,
  no clipped text, no stray marks, no garbled text.
- Kit `check` run after commit: see "Kit check" below.
- `main.py` is Python 3 stdlib only (`os`, `shutil`); it copies the
  shipped `entry.png` and performs no network access. The image is
  pre-rendered at build time, as the grading sandbox has no network.

## Kit check

- Ran `node cli/makefun.mjs check --kit <kit> --repo <repo>` from the
  downloaded 20261128 kit after the local commit (commit
  `ce6e3357e7f6c773f9a96866aa26394bae46be5d`), without transcripts.
  Result: **4 passed, 1 failed, 14 skipped, 5 checked at submission**.
  - PASS: `competition_open` (now is between the 28 Nov 2026 opening
    and the 30 Nov 2026 entry deadline), `snapshot` (7 files, 154,582
    bytes, within caps), `license_osi` (LICENSE declares MIT,
    OSI-approved), `entrypoint` (main.py at root, python3.13).
  - FAIL: `transcripts_present` — no transcripts were uploaded. This
    is expected at builder stage: the transcript bundle is made by
    the top-level agent from the recorded sessions when submitting
    (bundle must run from the top-level agent once its subagents have
    finished). Nothing for the builder to fix here.
  - SKIP: all other transcript checks (no session to read yet).
  - "At submission" (checked by the site when submitting, not by the
    local run): `repo_public`, `repo_owner` (commit carries
    `.makefun/owner.json` naming the account wallet), 
    `repo_created_after_open` (repo must be created after
    2026-11-28T00:00:00Z), `commit_in_repo` (commit must be pushed),
    `duplicate_snapshot` — all pending the next run's repo creation
    and push, which is out of scope for this builder task.

## Files

- `entry.png` — the entry image
- `render.py` — draws `entry.png` (build-time only, uses PIL)
- `main.py` — entrypoint: copies `entry.png` to the output dir
- `README.md`, `LICENSE` (MIT), `.makefun/owner.json`
