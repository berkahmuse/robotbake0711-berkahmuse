# The Big Hug — Robot Bake

![make.fun](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)
![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/berkahmuse/robotbake0711-berkahmuse/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/berkahmuse/robotbake0711-berkahmuse/reward.svg)

Entry for the make.fun bounty [One Image: A Friendly Robot Trying to Bake Bread](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef).

Close-up of a round orange robot hugging a giant lopsided boule almost as big as itself — one shoulder ballooned, the other slumped, three scoring slashes fanning down the crust. A flour handprint is stamped across its face screen; teal kitchen, warm glow.

## Run

```bash
python3 main.py            # writes /output/entry.png (1024x1024)
OUTPUT_DIR=. python3 main.py   # local test override
```

Pure procedural Pillow drawing, supersampled 2x and downscaled with LANCZOS.
Deterministic: repeated runs produce byte-identical PNGs. No network, no assets.
