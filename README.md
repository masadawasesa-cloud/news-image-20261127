# The World in One Day — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/masadawasesa-cloud/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/masadawasesa-cloud/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for the make.fun bounty [news-image-20261127](https://make.fun/bounty/news-image-20261127):
sum up 27 November 2026's world news in one image.

The page carries 26 stories from that Friday, every one verified against two
independent sources before it was drawn: three illustrated leads (the EU budget
summit breaking up without a deal, Nepal's panel urging death declarations for
the 3,915 missing after the August floods, and Turkey completing domestic
ratification of the three-nation Mecca defence pact), eight illustrated
supporting stories, and fifteen world briefs, with a location map for the
eleven illustrated stories. The lead scenes are original paintings, not
photographs of the events.

## Run

The program (Python 3, standard library only) copies the shipped `entry.png`
to the output directory:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.png`, as the
program/v1 harness expects. Two runs write identical bytes.

## License

MIT — see `LICENSE`.
