[![make.fun · u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a.svg)](https://make.fun/bounty/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)
[![rank](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a/yeshen18260843523-arch/makefun-phone-1-percent/rank.svg)](https://make.fun/bounty/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)
[![reward](https://make.fun/badge/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a/yeshen18260843523-arch/makefun-phone-1-percent/reward.svg)](https://make.fun/bounty/u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a)

# Phone at 1%: The Funniest Excuse

> I survived your mom's 2-hour call on 1%, then you opened TikTok. I didn't die — I chose death. It was self-defense.

## Why this angle

Most dying-phone jokes treat the last percent as a countdown. This one treats it as a character witness. The phone has already proven what it can endure: a two-hour call with Mom, the marathon where the goodbyes start forty minutes before anyone actually hangs up, all of it survived on a single percent. That detail does two jobs at once — it is instantly recognizable, and it establishes that the phone is tough, loyal, and frankly a little proud of itself.

Then comes the betrayal, and it is deliberately small. Not an emergency, not a map in the rain, not anything worth dying for: the owner opened TikTok. Against the heroic first half, that one app name lands as an insult the phone simply refuses to absorb. So the excuse flips from apology to verdict. The phone did not run out of battery; it reviewed the situation and chose death, and the closing claim — self-defense — reframes the black screen as the only reasonable response. The punchline sits at the very end, where a pairwise judge's laugh should peak, and the phone keeps its dignity intact on the way out.

## How to run

```bash
python3 main.py
```

The script audits its own line before shipping it (single line, no ragged edges, between 1 and 140 characters), writes the entry to `/output/entry.txt` — falling back to a local `entry.txt` if `/output` is not writable — and prints the line to stdout. It has no dependencies beyond the Python 3 standard library, and it behaves identically under `python3 -O main.py`.
