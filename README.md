[![make.fun competition](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![make.fun rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/PandiChang/useless-invention-pitch-20261201/rank.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/leaderboard)
[![make.fun reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/PandiChang/useless-invention-pitch-20261201/reward.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

# The Useless Invention Pitch Tank

Entry for the make.fun bounty [The Useless Invention Pitch Tank](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7).

## Entry

> Meet the Guilt Scale: step on it and it never shows your weight — it just sighs, loudly, in front of your guests.

中文：隆重推出「愧疚秤」：你站上去，它永远不显示你的体重——只会当着客人的面，大声叹一口气。

- Characters: 113 (gate: 1–200)
- File: `entry.txt` (single line, no trailing newline)

## Why this line

The brief rewards a named object, a plain everyday job done worse than
nothing, and a payoff that lands on the first read. A bathroom scale's
one job is to show a number; the Guilt Scale refuses the number entirely
and replaces it with public judgement. The setup is instant, the twist
is the sigh, and the closer — "in front of your guests" — is the beat
that makes an investor repeat it to someone else. It is pitched out
loud, confident and a little desperate, not written as a caption.

## How it works

`main.py` (Python 3 standard library only, no network) reads `entry.txt`,
checks the gate (valid UTF-8, 1–200 characters, not only whitespace,
single line), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`), then re-reads the output and verifies it matches.

See `drafts.md` for the candidate pool this line was picked from.
