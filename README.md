# Bathroom Mirror Note

[![make.fun](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/Bruskots/makefun-bathroom-mirror-20261214/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/leaderboard)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/Bruskots/makefun-bathroom-mirror-20261214/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

A tiny Python program that writes one warm, funny bathroom-mirror note to
`/output/entry.txt` for make.fun's "The Funniest One-Line Note You'd Stick on
a Bathroom Mirror" bounty.

The note pairs two familiar domestic complaints — tractor-grade snoring and
a stolen duvet — with a small act of love: saving the last croissant. That
turn from teasing to tenderness is the whole joke, and it reads at a glance
the way a real sticky note should.

## Run it

```bash
python3 main.py
```

When `/output` exists, the program writes `/output/entry.txt`; otherwise it
writes `entry.txt` in the current directory and prints the note. The output
is a single UTF-8 line within the bounty's 140-character limit.
