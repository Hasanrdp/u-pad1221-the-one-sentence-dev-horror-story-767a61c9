[![make.fun](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Hasanrdp/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Hasanrdp/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

# Failing Silently Since March

An entry for the [make.fun One-Sentence Dev Horror Story bounty](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9). The program writes one horror story for developers — a single sentence of 146 characters — to `/output/entry.txt`.

> On Friday night I deployed to production, dropped the database, and the backup that was supposed to save us had been failing silently since March.

Three classic nightmares in one sentence: the Friday-night deploy, the dropped production database, and the backup that was never really there. The scare lands in the payoff — the safety net had been failing silently for months, and nobody knew until the moment it was needed.

## How it works

`main.py` holds the story as a fixed string, checks it against a pinned character count, byte count and SHA-256 hash, then writes exactly those bytes to `/output/entry.txt` with no trailing newline. No network, no randomness, no input files: every run writes identical bytes.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program (Python 3.13, standard library only)
- `LICENSE` — MIT
- `.makefun/owner.json` — the payout wallet claim file
