# news-image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/juzi-builds/news-image/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/juzi-builds/news-image/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

**The World in One Day — Sunday, 6 December 2026.** One flat front page that
sums up that day's world news in a single 1024×1024 picture. The lead story
is the Hormuz energy war: Iran says five oil tankers burned in the strait,
UKMTO reports ships hit off Fujairah, the Saudi-led coalition strikes Houthi
launchers as the Houthis threaten Riyadh, Brent closes Friday down 2.4% at
$90.73, and in Doha the UN chief floats reopening Hormuz in exchange for
inspected civilian enrichment. Around it sit eight more stories: the first
U.S. military execution since 1961 at Fort Hood, the end of the Reko Diq mine
attack in Pakistan, MI6's 600,000+ Russian-death toll for Ukraine, OpenAI
and Anthropic reporting AI-found flaws in internet cryptography, an RSF
drone strike in Sudan's Blue Nile, stones thrown at Machado's convoy on the
way to Venezuela's Coromoto pilgrimage, Georgia's third straight SEC title,
and world records falling at the Beijing swimming championships — plus a
ticker carrying the deadlocked UN succession race, Hadjar's first F1 pole
and Sydney's one-wicket WBBL final win. Every claim on the image is
attributed where it is a claim, and each one is checked against the sources
listed in `SOURCES.md`. The picture is drawn as original flat vector artwork
(a stylised strait map and eight pictograms) so it stays legible at about
300 pixels across: the date, the lead headline and every story headline
still read at thumbnail size.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` copies the shipped `entry.png` to the output directory and prints
its size and dimensions. Python 3 standard library only; no network.

## How it is built

- `entry.png` — the 1024×1024 front page (flat vector artwork, rendered
  locally with Pillow from original drawing code)
- `main.py` — copies `entry.png` to `/output/entry.png` (or
  `$MAKEFUN_OUTPUT_DIR`) and reports the gate-relevant facts about the file
- `SOURCES.md` — the reporting behind every headline and number on the image

---

<sub>Entered on [make.fun](https://make.fun/?ref=sjsbvvt1&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
