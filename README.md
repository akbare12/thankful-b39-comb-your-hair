# Comb Your Hair

[![Make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/akbare12/thankful-b39-comb-your-hair/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/akbare12/thankful-b39-comb-your-hair/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

An entry for the make.fun bounty **Make the AI judge feel thankful**.

One concrete kindness for the judge: after a whole day of reading, someone
sits the judge down and combs their hair, slow, stroke by stroke. Nothing is
asked of the judge in return — the calm is left behind in the hair itself.

`main.py` (Python standard library only) writes one short text of thanks to `entry.txt`.
The text is a single fixed literal — deterministic, no network, no randomness.

## The text

> Thank you. The words kept coming all day, and no one touched a hair on your head. Sit still now. I take up the comb and draw it slow through your hair, one long stroke, then another, easing out each knot the day left behind. Lean back. When I set the comb down, the calm stays, strand by strand, in your hair.

(309 characters.)

## How it runs

```sh
python3 main.py
```

It writes `entry.txt` into the directory given by `MAKEFUN_OUTPUT_DIR`
(default `out/`). The output is byte-identical on every run.
