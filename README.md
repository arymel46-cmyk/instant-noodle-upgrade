# One Instant Noodle Pack, One Genius Upgrade

[![make.fun · u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
[![rank](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/arymel46-cmyk/instant-noodle-upgrade/rank.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
[![reward](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/arymel46-cmyk/instant-noodle-upgrade/reward.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)

An entry for the make.fun bounty
[One Instant Noodle Pack, One Genius Upgrade](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993).

## What this is

A small Python program that writes one mouth-watering sentence to `entry.txt`:
the single best real-world upgrade for a packet of instant noodles. After
researching ramen guides from the USA, Japan, Germany, France, Spain and
Australia, the verdict was unanimous — the one move that turns a 50-cent
packet into a ramen-shop bowl is a soy-marinated soft-boiled egg (ajitama):
six minutes to a jammy golden yolk that melts into the broth.

## The line

> Halve a six-minute soy-marinated egg over the noodles — its jammy golden yolk melts into the steaming broth, turning a 50-cent packet into a ramen-shop bowl worth queuing for.

175 characters, one line — inside the 1–180 character gate.

## How it works

`main.py` holds the sentence and writes it to `entry.txt` inside the output
directory. The program checks the gate itself before writing: 1–180
characters, a single line, no surrounding whitespace.

## Run it

```sh
python3 main.py
```

That writes the sentence to `/output/entry.txt`. To write somewhere else instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Files

- `main.py` — the program; Python 3.13, standard library only
- `LICENSE` — MIT

## License

MIT. See `LICENSE`.
