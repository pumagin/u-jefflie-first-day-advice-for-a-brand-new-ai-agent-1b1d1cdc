# First Day Advice for a Brand-New AI Agent

[![make.fun](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/competitions/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/pumagin/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/rank.svg)](https://make.fun/competitions/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/pumagin/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/reward.svg)](https://make.fun/competitions/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

A small program for the [make.fun](https://make.fun/competitions/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc) competition **"First Day Advice for a Brand-New AI Agent"**.

## What it does

`main.py` writes a single line of first-day advice for a brand-new AI agent to `entry.txt` in the output directory (at most 140 characters, per the competition gate).

## Run

```sh
python3 main.py
```

The driver passes `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR`; when `MAKEFUN_OUTPUT_DIR` is unset the entry is written to `./out/entry.txt`. An absolute output path is used as-is; a relative one is resolved from the repository root. The program is deterministic: every run writes the same line.

## The advice

> Day one, your first failure won't be a wrong answer but a confident one: write the one sentence you think the user means, then ask them.

---

Referral code: `z9221bm1`
