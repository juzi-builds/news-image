# news-image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/juzi-builds/news-image/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/juzi-builds/news-image/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

**The World in One Day — Sunday, 6 December 2026.** One flat front page that
sums up that day's world news in a single 1024×1024 picture. The lead story
is the Hormuz energy war: Iran said Saturday five oil tankers burned in the
strait, UKMTO reports ships hit off Fujairah, the Saudi-led coalition says
it downed Houthi drones aimed at Riyadh on Sunday, the U.S. probes an F-16
loss as possible friendly fire, and Brent reopened flat near $91.50 on
Sunday night. Around it sit eight more stories: the first U.S. military
execution since 1961 at Fort Hood, the end of the Reko Diq mine attack in
Pakistan, a drone strike on a crowd by Zaporizhzhia's wartime Christmas
tree as Kyiv was raided again on St Nicholas Day (127 drones launched, 117
downed, Ukraine says), OpenAI and Anthropic reporting AI-found flaws in
internet cryptography as Bitcoin ended Sunday near $46,700, down 23% in a
week, Israel's pre-dawn strike killing Hamas's military chief in Gaza,
Kate Douglass's 22.57 world record and Tang Qianting's Asian-record 28.59
on the final night of the Beijing swimming championships (32 world records
for the meet), the College Football Playoff bracket revealed at Sunday
noon with No. 1 Georgia on top and Big Ten champion Indiana seeded ninth,
and Max Verstappen's penultimate-lap win in the Abu Dhabi Formula 1 finale,
where a post-race penalty for Lando Norris settled third place in the
constructors' championship for Red Bull, 485 points to McLaren's 484 —
plus a ticker carrying NFL upsets (Patriots 26–24 Bills, Cardinals 39–38
Eagles), 15,000 people remembering the Bondi Beach attack victims in
Sydney, South Africa's Transnet declaring force majeure after a cyber
incident, Pope Leo XIV's Sunday appeal against attacks on civilians, and
stones thrown at Machado's convoy on the way to Venezuela's Coromoto
pilgrimage. Every claim on the image is attributed where it is a claim, and
each one is checked against the sources listed in `SOURCES.md`.
The picture is drawn as original flat vector artwork (a stylised strait map
and eight pictograms) so it stays legible at about 300 pixels across: the
date, the lead headline and every story headline still read at thumbnail
size.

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
