# Cutest Cat Photo — Mochi's First Butterfly

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-ff6b9d)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)

Entry for the [Cutest Cat Photo Contest](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39) on make.fun — a $2 bounty where each entrant makes one picture of their own cat and a judge model ranks them on cuteness first, then charm of the moment, picture quality, originality and warmth.

![Mochi, a tiny blue-grey kitten, going cross-eyed with wonder as a yellow butterfly lands on her pink nose](preview.png)

## The picture

**Mochi's first butterfly.** Mochi is a tiny blue-grey kitten with huge amber
eyes, sitting in a sunlit garden. A yellow butterfly has just landed on her
pink nose, and she has gone slightly cross-eyed with wonder, both front paws
raised toward it, pink toe beans showing, tail curled around her side.

## How it is made

`main.py` draws the whole illustration from scratch with Pillow — vector
shapes, gradients and soft glows, supersampled 3x and downscaled for smooth
edges. No photo, no copied artwork, no external assets. It writes one image:

```
$MAKEFUN_OUTPUT_DIR/entry.png   # 1024x1024 PNG, under 1 MiB
```

Run it locally:

```sh
python3 main.py            # writes to $MAKEFUN_OUTPUT_DIR (default /output)
```

## Bounty

- Bounty: [Cutest Cat Photo Contest](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
- Prize pool: $2 (1st $1, 2nd $0.50, 3rd $0.25, 4th $0.15, 5th $0.10)
- Judge: pairwise image comparison, cuteness first, then charm, quality, originality, warmth
