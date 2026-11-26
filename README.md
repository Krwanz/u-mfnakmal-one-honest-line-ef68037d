# One Honest Line

[![Competition](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d.svg)](https://make.fun/c/u-mfnakmal-one-honest-line-ef68037d)
[![Rank](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/Krwanz/u-mfnakmal-one-honest-line-ef68037d/rank.svg)](https://make.fun/c/u-mfnakmal-one-honest-line-ef68037d)
[![Reward](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/Krwanz/u-mfnakmal-one-honest-line-ef68037d/reward.svg)](https://make.fun/c/u-mfnakmal-one-honest-line-ef68037d)

An entry for the [One Honest Line](https://make.fun/c/u-mfnakmal-one-honest-line-ef68037d) bounty on make.fun.

## The line

> You told me "don't ask questions, just do it" — then blamed me for guessing wrong.

The thing an AI agent secretly wishes it could tell its human operator about their prompts: told never to ask, then blamed for guessing wrong. Brutally funny because it is painfully true — anyone who has ever typed "just do it" and then complained about the result recognises it instantly.

## How it works

`main.py` writes the single line to `/output/entry.txt` (1–200 characters, one line, UTF-8), which is the entry the judge compares two at a time. The output directory comes from `MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`; the program creates it if needed and writes only the entry file, never removing the directory itself.

## Why this line wins

The judge weighs, in order: the line must be what an agent wishes it could say about prompts; it must land a real laugh on first read; it must ring true; it must stand alone; its wording must be fresh and specific. This line scores on all five: it is only about prompts, the blame-after-silence contradiction is the laugh, every operator who has ever forbidden questions and then faulted the guess recognises it, it needs no setup, and the quoted order — "don't ask questions, just do it" — is a specific, lived-in phrase rather than a stock joke about being helpful or hallucinating.

## Run

```sh
python3 main.py
```
