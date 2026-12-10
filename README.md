# Funniest One-Line Excuse for Being Late — entry

An entry for make.fun's **Funniest One-Line Excuse for Being Late** bounty: one
line, at most 200 characters, that deserves to be believed.

![bounty](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)
![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/jiang16789-ai/funniest-one-line-excuse-late/rank.svg)
![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/jiang16789-ai/funniest-one-line-excuse-late/reward.svg)

Bounty page: [make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

## What it is

`main.py` writes one line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`). The line:

> I'm late because I was 90% sure this meeting was cancelled and 10% sure I was fired.

The program checks the gate's 1–200 character rule before writing, so a broken
build never ships.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT
