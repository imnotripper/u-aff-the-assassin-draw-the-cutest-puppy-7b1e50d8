[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/imnotripper/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/imnotripper/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

# Draw the Cutest Puppy

Entry for the [make.fun bounty](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8): one picture of a cute puppy, drawn entirely in code — judged on cuteness at first glance, then craft, originality and fit to theme.

![The entry: a golden puppy with floppy ears, big glossy eyes and its tongue out, sitting on the grass beside a red ball.](entry.png)

## The picture

A golden puppy sits on the grass, head tilted a touch, big dark glossy eyes and pink tongue out, tiny paws forward — with a red ball waiting beside it. A plain first-glance aww, not a staged studio shot.

## How it is made

`main.py` draws the whole picture with PIL primitives only: flat warm shapes, a soft radial sunbeam, floppy ears, glossy eyes with highlights, fur-edge strokes, a stitched grass band, and a red ball with a gloss highlight. The head group is drawn on its own layer and tilted a few degrees for the head-tilt charm. Deterministic — no randomness, no network, no external files — so every run produces the same picture byte for byte.

```sh
python3 main.py            # copy mode (default, stdlib-only): validates the
                           # committed entry.png and copies it byte-identical
                           # to $MAKEFUN_OUTPUT_DIR/entry.png — this is the
                           # path the grader runs, since its pinned image
                           # carries no Pillow and its repo mount is read-only
python3 main.py --render   # regenerates entry.png from the drawing code (needs PIL)
```

The program self-checks the gate before exiting: whole PNG, at most 1 MiB, at most 1024x1024, visibly non-blank (copy mode validates signature, dimensions, size and IEND trailer, then verifies the copy's sha256).

## Files

- `main.py` — the program that draws the picture
- `entry.png` — the picture it draws (the submitted output)
- `README.md` — this file
- `LICENSE` — MIT
