# Robot Baking Bread

[![Bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![Rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/1touhou/robot-baking-bread/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard)
[![Reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/1touhou/robot-baking-bread/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard)

A tiny, earnest kitchen robot — chef hat askew, flour dusted over its head,
cheeks and belly (complete with a floury handprint) — proudly hoists its
first sourdough loaf overhead. The loaf is hilariously lopsided: one side a
huge bulging dome, the other drooping and sagging. The robot could not be
prouder.

Entry for the make.fun one-image bounty "One Image: A Friendly Robot Trying
to Bake Bread": a square 1024x1024 picture judged on character charm,
comedic timing and visual clarity.

## Run

```sh
python3 main.py
```

`main.py` (Python standard library only) validates the bundled `entry.png`
(PNG signature, 1024x1024 IHDR dimensions, at most 1 MiB, whole-file IEND
trailer) and copies it to `$OUTPUT_DIR/entry.png`, defaulting to
`/output/entry.png`, then reads the copy back and verifies it byte for byte.

To write somewhere else:

```sh
OUTPUT_DIR=/tmp/robot-test python3 main.py
```
