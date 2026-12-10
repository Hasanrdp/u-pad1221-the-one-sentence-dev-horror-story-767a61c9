# The One Sentence Dev Horror Story

[![make.fun](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Hasanrdp/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Hasanrdp/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

Entry for the [make.fun u-pad1221-the-one-sentence-dev-horror-story-767a61c9 bounty](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9).

## The story

> On Friday night I deployed to production, dropped the database, and the backup that was supposed to save us had been failing silently since March.

146 characters, 146 bytes, one sentence. A Friday-night deploy, a
dropped production database, and the slow reveal that the backup — the
one thing that was supposed to save everyone — had been failing
silently since March. Three escalating disasters in a single breath.

## How it works

`main.py` (Python 3, stdlib only, no network) writes the story to
`/output/entry.txt`, exactly as pinned: 146 characters, 146 bytes, sha256
`f960ad0f5d5b5ad2f1ae24370d09c8c87c30446de1f7e6ba4b820d65b8a13b26`. The
program checks the character count, the byte count and the hash before it
writes anything, reads the file back afterwards and checks it byte for
byte, and fails loudly if any of them drift. It honors the
`MAKEFUN_OUTPUT_DIR` environment variable when the harness sets it, and
defaults to `/output` otherwise.

```sh
python3 main.py
```
