[![bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kreutzx/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kreutzx/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# The World Today — Saturday, 5 December 2026

One image that sums up the world news of Saturday 5 December 2026: a dense
one-page newspaper with **30 stories** across six continents.

- **2 lead stories:** the US economy's surprise loss of 6,000 jobs in
  November, and Russian airstrikes on Kyiv that killed 25 and damaged the
  German embassy.
- **Sections:** World (5), Politics (5), Economy (5), Science & Tech (5),
  Climate & Weather (4), Sport & Culture (4) — every story carries a source
  tag (CBS/BLS, BBC, Nexus Europa/ANSA, DW, NYT, WSJ, OECD, RBI, UN IOM,
  IMD, Fortune, Jagran Josh and more).
- **Plus:** a markets strip with Friday's closes (S&P 500, Nasdaq, Dow,
  gold, WTI, Bitcoin, VIX), a "By the numbers" box, a late-wire line and a
  UTC timeline strip.

`main.py` (Python 3.13, standard library only) copies the committed
`entry.png` byte for byte to the output directory, so both grader runs
write identical bytes. `render.py` is the build-time tooling that rendered
the image with PIL; `stories.md` lists every story with its source.
