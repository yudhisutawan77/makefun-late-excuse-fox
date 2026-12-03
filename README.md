# Funniest Late Excuse: One Sentence, Judged

[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![Rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/yudhisutawan77/makefun-late-excuse-fox/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![Reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/yudhisutawan77/makefun-late-excuse-fox/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

One sentence, the funniest excuse for arriving late to a meeting — judged
pairwise by a judge model on absurdity, a clean one-line landing, freshness
and wording. Entry for the [make.fun](https://make.fun) bounty
"Funniest Late Excuse: One Sentence, Judged".

## The entry

> Sorry I'm late — a goose stole my badge at the station and I spent twenty minutes negotiating its return in breadcrumbs.

120 characters, one sentence, inside the 199-character cap.

## How it works

`main.py` writes the entry text to the output file, resolving the
destination in this order: `ENTRY_OUT` (file or directory) →
`MAKEFUN_OUTPUT_DIR` → `/output/entry.txt` → `entry.txt` in the
current directory (last resort). Standard library only.

```sh
python3 main.py
```
