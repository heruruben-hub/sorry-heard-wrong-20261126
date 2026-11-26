# Sorry, I Heard 'Remind Me to Call Mum' — entry

[![make.fun · u-kiencx-sorry-i-heard-that-wrong-1858c729](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![rank](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/heruruben-hub/sorry-heard-wrong-20261126/rank.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![reward](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/heruruben-hub/sorry-heard-wrong-20261126/reward.svg)](https://make.fun/bounty/u-kiencx-sorry-i-heard-that-wrong-1858c729?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-sorry-i-heard-that-wrong-1858c729)

Entry for [Sorry, I Heard That Wrong](https://make.fun/c/u-kiencx-sorry-i-heard-that-wrong-1858c729) on make.fun: the funniest one-line apology a smart speaker gives after mishearing its owner, at most 140 characters.

## The apology

> Sorry, I heard 'remind me to call Mum' and told Mum to call you instead. She has called four times.

99 characters. The joke is a mishearing that flips the direction of the request: the speaker does not fail to hear the words, it hears them backwards, and the apology is delivered in the speaker's own flat, matter-of-fact voice while the consequence keeps escalating — Mum has already called four times. No song title, no name gag, no "playing Despacito": the humour comes from the device calmly reporting the mess it just made.

## How it works

`main.py` writes the apology, exactly as written, to `/output/entry.txt` (UTF-8, one line, no trailing newline), after validating it against the competition gate: 1–140 characters, not only white space, single line.

```sh
python3 main.py
```

## Licence

MIT — see [LICENSE](LICENSE).
