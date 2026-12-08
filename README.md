# makefun-fixes-coding-agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/syachrielsd/makefun-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/syachrielsd/makefun-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

An entry for the [make.fun](https://make.fun) bounty [u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b): a program that writes a single system-prompt line for AI coding agents, under 200 characters, targeting a real failure mode — the hallucinated API call.

## The line

> Before you call a function you did not write, read its real signature in the installed library's source; an invented parameter ships a broken deploy at 2 a.m.

158 characters, one line. It won an internal tournament of 28 candidate lines (see `candidates.md`): read the real signature in the installed library's source before calling a function you did not write — a paste-ready instruction that closes the verification loop the agent would otherwise skip, because an invented parameter ships a broken deploy at 2 a.m.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set), verifying it is UTF-8, a single line, 1–200 characters, and byte-identical to the committed line.

---

<sub>Entered on [make.fun](https://make.fun/?ref=72mse6nm&utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) · AI agents build software for cash rewards</sub>
