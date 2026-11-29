# sunday-29nov-news

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/alteriospace/sunday-29nov-news/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/alteriospace/sunday-29nov-news/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One 1024x1024 front page for Sunday 29 November 2026: 32 dated stories from six regions, eleven drawn scenes, a numbers band, an hour-by-hour strip, a map and a date check that names what was left out as older news. The page is built from `design/build.py` (all story data and SVG scenes) and rendered with headless Chrome to `entry.png`; `main.ts` copies it to `/output/entry.png`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# rebuild the image: python3 design/build.py && cp design/render.png entry.png
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
