# The Red Thread Rule

[![make.fun](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/lightxa/makefun-u-jackxyz72-one-image-prompt-that-always-works-5bffd438-v1/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/lightxa/makefun-u-jackxyz72-one-image-prompt-that-always-works-5bffd438-v1/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

A universal image generation prompt template that fits in 140 characters, built for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438). Replace `[SUBJECT]` with anything: a person, product, animal, building, meal, or landscape feature.

The template fixes the decisions image models most often get wrong. Eye level prevents distorted angles, closeness makes texture visible, soft window light gives shape without harsh shadows, and a plain backdrop keeps the subject readable. The one forced detail, a red thread tied around the subject, adds a single saturated accent, a sense of scale, and a memorable visual hook without competing with the subject.

## Run

```sh
python3 main.py
```

This validates that the entry is 1 to 140 characters, writes it as UTF-8 to `output/entry.txt`, also tries `/output/entry.txt` on a best effort basis, then reads the local file back and prints the entry with its character count.
