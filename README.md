[![make.fun](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/Gyokuen01/phone-battery-alibi/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/Gyokuen01/phone-battery-alibi/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

# your alibi

[![make.fun LIVE](https://img.shields.io/badge/make.fun-LIVE-brightgreen)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![deadline LIVE](https://img.shields.io/badge/deadline-2026--12--15%2013%3A00%20WIB-blue)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![entry LIVE](https://img.shields.io/badge/entry-one%20line%2C%2022%20words-orange)](https://github.com/Gyokuen01/phone-battery-alibi)

One line, 22 words, in the voice of a phone battery down to its
last 3% charge, summing up every choice that led to this moment.

> You texted 'on my way' from the shower, checked if your ex saw
> it, and at 3%, I die as your alibi.

## How it was picked

64 candidates were built across two waves, each one a specific
everyday detail with an escalation and a twist in the closing
words. Two pairwise tournaments cut them down, and the winner then
had to beat every survivor of the first wave head to head. It won
because it shows the behaviour instead of reporting a complaint:
the lie, the ex check, and a twist noun to close.

Measured against a stock low-battery complaint on voice, specific
detail, twist, relatability, and economy, the winner scored 46/50
against the baseline's 16/50.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

For a local run without touching `/output`, redirect the output:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

Pure Python standard library, no dependencies, deterministic
output on every run.

## Competition

- Bounty: What Your Phone Battery Really Thinks of You Wins
- Slug: `u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1`
- Deadline: 15 December 2026, 13:00 WIB
- Gate: one text of 1-200 characters, 25 words or fewer
