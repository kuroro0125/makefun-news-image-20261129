# The Daily Globe — Sunday, 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/kuroro0125/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/kuroro0125/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

One newspaper front page summing up the world's news of Sunday,
29 November 2026, as a single 1024×1024 image.

## What's on the page

- **Lead:** Spain votes in a snap general election, called over the
  failed emergency housing measures, with the conservative People's
  Party ahead in final polls.
- **Secondaries:** Trump saying he asked Putin to pull back military
  action across Europe; the US regulator approving SpaceX's orbital
  AI data-centre network.
- **In brief:** the 6.7 earthquake in Kamchatka, 14 migrants dead en
  route to the Canary Islands, the tribunal rejecting Argentina's bid
  to pause the Sea Lion oil project, US third-quarter growth revised
  to 4.3%, clashes in Tirana, and New York's 100th Thanksgiving Day
  Parade — plus Friday's markets (S&P 500 +1.6%, Nasdaq +2.3%).

## How it is built

`draw29.py` renders the whole page with Pillow from a fixed layout
and fixed content: masthead, dateline, lead block with a drawn panel,
two secondary columns, a briefs strip and a markets line. The render
is deterministic — no timestamps, no randomness — so rendering twice
gives byte-identical PNGs. `main.py` (standard library only) copies
the shipped `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The output is `out/entry.png` (1024×1024, under 1 MiB).
