# The World in One Image — Friday, 4 December 2026

One 1024×1024 image summing up world news of Friday 4 December 2026:
40 stories, 11 regions, 21 fields — every story first reported on 4 Dec 2026,
with a named source and a verification badge (CONFIRMED / REPORTED / OFFICIAL /
CLAIM) on every card.

## The day's lead stories

- **Jobs shock:** the US shed 6,000 jobs in November (vs +90,000 expected);
  Nasdaq fell 2.37% as Nvidia (−7.8%) and AMD (−8.0%) led an AI sell-off.
- **Democrats take their 260th House seat** — Jake Johnson flipped
  Minnesota's 1st District, the largest Democratic majority since 1990.
- **Blast kills 5 at Russia's Sarov nuclear-weapons lab**; officials say no
  radiation leaked.

Also inside: the Kremlin's fake Burnham–Macron transcript, Congo's Ebola toll
passing 6,162 deaths, TSMC's extra $100bn US pledge, a Houthi strike killing
Syria's navy chief, Kim Jong Un's return from his first state visit to China,
record poverty in France, and a 95% chance of a Fed hike on 9 December.

## Files

- `draw.py` — renders `entry.png` at build time (PIL, drawn entirely in code,
  no external images). Run: `python3 draw.py`
- `entry.png` — the submitted image (1024×1024, ≤ 1 MiB)
- `main.ts` — copy-only entrypoint: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR` (default `/output`), checking PNG magic, size and
  dimensions, and verifying the copy byte-for-byte. Run:
  `MAKEFUN_OUTPUT_DIR=out node main.ts`

## Sources

AP, Reuters, BBC, NYT, WSJ, Politico, Axios, Semafor, Xinhua, Nikkei,
The Information, CDC, BLS. All events happened or were first reported on
4 December 2026.

## License

MIT — see `LICENSE`.
