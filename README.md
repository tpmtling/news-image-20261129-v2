# news-image-20261129-v2

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/tpmtling/news-image-20261129-v2/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/tpmtling/news-image-20261129-v2/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

THE WORLD TODAY — a one-page newspaper front page summing up 29 November 2026's world news in a single image. Lead story: Taiwan's opposition KMT wins 11 of 22 local posts and the nuclear referendum passes with 62% voting yes. Also inside: two tankers hit mines and burn near the Strait of Hormuz, Spain votes in a snap general election, the Kunar school blast toll rises to 10 dead and 110 hurt, Spain reaches the Davis Cup final, and the 100th Macy's Thanksgiving parade steps off a day late after the storm. The entry is rendered offline with Pillow (`render.py`); `main.py` is standard library only and copies the pre-rendered `entry.png` to the output directory, so it runs in the scorer's python:3.13-slim image.

## Run it

```sh
python3 render.py   # draws entry.png (needs Pillow, local only)
python3 main.py     # copies entry.png to $MAKEFUN_OUTPUT_DIR (default /output)
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=fpwjs2j2&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
