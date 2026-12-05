# One Egg, One Legendary Breakfast

[![make.fun competition](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![make.fun rank](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/h05meigames2/one-egg-breakfast-05des26/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)
[![make.fun reward](https://make.fun/badge/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22/h05meigames2/one-egg-breakfast-05des26/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22)

Entry for the [make.fun bounty "One Egg, One Legendary Breakfast"](https://make.fun/bounty/u-mfnakmal-one-egg-one-legendary-breakfast-92906f22): one photograph of a legendary breakfast made from a single egg and whatever is already in the kitchen.

## The dish

One sunny-side-up egg, its yolk glossy and just set, served with crisp
bacon and buttered toast on a plain plate, shot in warm morning light.
One egg, stretched by plain kitchen ingredients into a breakfast worth
sitting down for.

## The entry

`main.py` (Python 3 stdlib only, no network, deterministic) writes the
bundled photograph to `$MAKEFUN_OUTPUT_DIR/entry.png` (fallback `/output`).
The photograph is bundled in this repo at `assets/entry.png` because the
grading sandbox has no network.

## How it works

1. The bundled photograph is checked against the gate before copying:
   a whole PNG, at most 1 MiB (1,048,576 bytes) and at most 1024x1024 pixels.
2. It is copied to `entry.png` in the output directory.
3. The copy is verified byte-for-byte (SHA-256) against the bundled file,
   then re-checked for size and dimensions, and written with mode 0644.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
ls -l /tmp/out/entry.png
```
