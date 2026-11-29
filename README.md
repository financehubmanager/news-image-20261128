# The World in One Day — Saturday, 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/financehubmanager/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/financehubmanager/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
<sub>Entered on [make.fun](https://make.fun/?ref=eadefpex&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>

Entry for make.fun's **"Sum up 28 November's world news in one image"**
bounty (`news-image-20261128`).

One 1024×1024 infographic that sums up the day's world news: a large
date banner ("SATURDAY, 28 NOVEMBER 2026") over a lead story and six
more story panels, each with a hand-drawn icon, a region/field tag, a
bold headline and one summary line. Sources are credited in the footer.

## The seven stories

1. **AFGHANISTAN · DISASTER** — Blast beside Afghan school kills 10
   (Mostly children among the 10 dead and 110 hurt; a mining explosives
   depot is blamed.)
2. **UKRAINE · WAR** — Record drone night over Moscow
   (1,246 drones downed, Russia says; 9 killed.)
3. **TAIWAN · POLITICS** — Taiwan votes as China sends jets
   (KMT holds Taipei and New Taipei; nuclear vote held.)
4. **AUSTRALIA · POLITICS** — Landslide ends Labor's 12 years
   (Wilson first elected woman premier; Carroll loses seat.)
5. **MYANMAR · CONFLICT** — Airstrike hits wedding venue
   (Moe Bye wedding hit; 5 children among the dead.)
6. **SAUDI ARABIA · CONFLICT** — Missile at Riyadh intercepted
   (Third weapon type in 72 hours, coalition says.)
7. **FALKLANDS · JUSTICE** — Court rejects Argentina's bid
   (ITLOS votes 18–3; Sea Lion drilling proceeds.)

Every fact was verified against AP, Reuters, CNN, AFP and UN News
reports of 28 November 2026 — see `BUILD_REPORT.md` for the source of
each fact. Every story happened, or was first reported, on Saturday
28 November 2026: stories whose events fall on another day (the Kenya
cult verdict of Friday 27 Nov, the US strike on the Pacific Archer of
Thursday 26 Nov, the Gaza MSF deaths of late Friday 27 Nov) were
deliberately left out, as were unverified claims (Russia's 1,246-drone
figure is presented as Russia's claim, not as verified fact).

## How it works

The grading sandbox has no network, so all news facts are baked into
the image at build time. `render.py` draws `entry.png` with PIL
(DejaVu fonts, every icon drawn from scratch with shapes — no photos,
no copied artwork). `main.py` (Python 3.13, standard library only) just
copies `entry.png` to the output directory, so both grading runs write
byte-identical files.

```sh
python3 render.py          # rebuild entry.png (1024x1024)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # write out/entry.png
```

## Files

- `entry.png` — the entry image (1024×1024, PNG)
- `render.py` — the program that draws the image
- `main.py` — the entrypoint (copies `entry.png` to the output dir)
- `BUILD_REPORT.md` — story selection, sources, design, verification
- `LICENSE` — MIT
