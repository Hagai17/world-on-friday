# The World on Friday — 27 November 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounties/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Hagai17/world-on-friday/rank.svg)](https://make.fun/bounties/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=world-on-friday-rank)
[![reward](https://make.fun/badge/news-image-20261127/Hagai17/world-on-friday/reward.svg)](https://make.fun/bounties/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=world-on-friday-reward)

Entry for the make.fun bounty
[news-image-20261127](https://make.fun/bounties/news-image-20261127):
one newspaper front page summing up the world's news of Friday,
27 November 2026.

## What's on the page

**63 sourced stories, 7 regions, one front page:**

- a UTC timeline strip of the day (00:00–24:00) across the top;
- 3 illustrated lead stories — Washington's sweeping new tariffs on
  China, the EU and a dozen partners; drones killing two Italian
  technicians in Kuwait as the Iran war widens; Congo's Ebola outbreak
  passing 12,021 cases and 5,904 deaths;
- 27 numbered stories, every one labelled **CONFIRMED** (two or more
  independent wires) or **REPORTED** (single-source / official claim)
  with its source named — AP, Reuters, BBC, CNN, CNBC, France 24;
- a markets ticker (Brent $94.71, Bank of Korea 3.25%, the November
  tech rout);
- 33 regional one-liners with flags across the Americas, Europe, the
  Middle East & Africa, Asia-Pacific and world/science;
- a world map whose numbered pins match the numbered stories;
- a **DATE CHECK** box listing the older stories deliberately left
  out (the Huang resignation of 12 Nov, the November 2025 train
  attack behind Thursday's verdict, the 2018 Sandpapergate scandal
  behind Cricket Australia's new forum, Congo's superseded case
  count) — stale news is named, not smuggled in.

## Run

```sh
python3 main.py
```

Writes the front page to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set). The image
is a 1024×1024 PNG. `page.html` is the hand-built source of the page;
it was rendered once with a headless browser into `entry.png`, and
`main.py` delivers those exact bytes, so every run is identical.

## License

MIT — see `LICENSE`.
