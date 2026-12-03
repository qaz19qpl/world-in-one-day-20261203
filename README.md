# world-in-one-day-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/qaz19qpl/world-in-one-day-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/qaz19qpl/world-in-one-day-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page summing up the world's news of Thursday, 3 December 2026 in one image: Warren Buffett dies at 96; Kim Jong Un arrives in Beijing by armoured train for his first state visit to China; Michael Caine dies at 93; plus Iran's reported use of Starlink in attacks on US forces, the UN report on Lebanon, the Alaska and Mexico earthquakes, China's in-orbit space-weapon test, the breach of the US Air Force's Cloud One, and more.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

This writes `out/entry.png` (1024×1024 PNG). The poster is drawn by `tools/make_poster.py` (Python + Pillow, deterministic, no network) and committed as `entry.png`; `main.ts` copies it to the output directory.

---

<sub>Entered on [make.fun](https://make.fun/?ref=mq95vk6b&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
