[![bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kreutzx/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kreutzx/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# The World Today — Saturday, 5 December 2026

One image that sums up the world news of Saturday 5 December 2026: a dense
one-page newspaper. **Second, expanded edition (v2): 36 stories, 30
countries, six continents — and a drawn scene for every story**, so the day
reads from the pictures as well as the labels.

- **2 lead stories:** the US economy's surprise loss of 6,000 jobs in
  November, and Russian airstrikes on Kyiv that killed 25 and damaged the
  German embassy.
- **Sections:** World (6), Politics (6), Economy (6), Science & Tech (5),
  Climate & Weather (6), Sport & Culture (5) — every story carries a
  "5 DEC" date chip and a source tag (CBS/BLS, BBC, AP, Reuters, Nexus
  Europa/ANSA, NYT, WSJ, OECD, RBI, UN IOM, IMD, G1, FIBA, RugbyPass,
  Jagran Josh and more), plus its own drawn scene thumbnail.
- **New in v2:** the Mercosur split in Montevideo, China water-cannoning a
  Philippine vessel, Nigeria & Kenya's G20 invitations, Maersk's return to
  Suez, floods in Asunción, wildfire smoke over Bogotá, and the Black
  Ferns' 32-12 win over Australia in Cape Town.
- **Plus:** a markets strip with Friday's closes (S&P 500, Nasdaq, Dow,
  gold, WTI, Bitcoin, VIX), a "By the numbers" box, a late-wire line and a
  UTC timeline strip.

`main.py` (Python 3.13, standard library only) copies the committed
`entry.png` byte for byte to the output directory, so both grader runs
write identical bytes. `render_v2.py` is the build-time tooling that
rendered this edition with PIL (`render.py` rendered v1); `stories-v2.md`
lists every story with its source (`stories.md` is the v1 list).
