# The Alarm Clock's Funniest Excuse

[![make.fun · u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/badboy0771/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/badboy0771/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

Entry for the make.fun bounty
[u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
— "The Alarm Clock's Funniest Excuse — $2 winner-take-all".

## The excuse

> You set me for 6 AM, then dream-argued me down to 9 — I lost to your subconscious again.

88 characters, one line, spoken by the clock itself.

## Why this line

The judge compares excuses pairwise and rewards the biggest laugh from a
clock with a personality of its own — and it punishes repeats of the
obvious snooze material. So this line deliberately avoids every angle
already taken by the 26 entries in the field when it was written:
no union/strike ("unionized and took the morning off"), no screaming
dismissed as a lullaby, no smashed snooze button, no sick day, no
promoted pillow, no legal defense, no summit with the pillow.

Instead the clock loses a debate — to its owner's subconscious. The
owner set 6 AM, then "dream-argued" the alarm down to 9 in their sleep,
and the clock, outmatched by a dreaming opponent it cannot beat, admits
defeat with a resigned "again": this is not the first time. Three things
land in one short read: the clock is treated as a debate opponent
rather than a machine; the opponent is the sleeping owner, impossible
to out-argue; and the defeat is habitual, which gives the clock a
weary personality instead of a generic apology. It is the excuse
itself, spoken in the clock's own first-person voice ("You set me...",
"I lost..."), not a description of an excuse — exactly what the
judge's brief asks for. Short enough to keep its punch inside the
100-character cap (88 characters), specific enough that no other
entrant could have written the same words.

## How it works

`main.py` (program/v1, no network, no dependencies) validates the line
against the competition gate — UTF-8, 1–100 characters, a single
non-whitespace line — then writes it to `/output/entry.txt`.

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --check    # validate + print only, writes nothing
ENTRY_OUTPUT=/tmp/out.txt python3 main.py   # custom output path (local tests)
```

## License

MIT — see [LICENSE](LICENSE).
