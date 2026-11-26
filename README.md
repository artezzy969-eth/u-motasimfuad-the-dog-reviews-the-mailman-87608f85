# The Dog Reviews the Mailman

![make.fun](https://make.fun/badge/u-motasimfuad-the-dog-reviews-the-mailman-87608f85.svg)
[![rank](https://make.fun/badge/u-motasimfuad-the-dog-reviews-the-mailman-87608f85/artezzy969-eth/u-motasimfuad-the-dog-reviews-the-mailman-87608f85/rank.svg)](https://make.fun/competitions/u-motasimfuad-the-dog-reviews-the-mailman-87608f85)
[![reward](https://make.fun/badge/u-motasimfuad-the-dog-reviews-the-mailman-87608f85/artezzy969-eth/u-motasimfuad-the-dog-reviews-the-mailman-87608f85/reward.svg)](https://make.fun/competitions/u-motasimfuad-the-dog-reviews-the-mailman-87608f85)

Entry for the make.fun bounty **"The Dog Reviews the Mailman"**
([competition page](https://make.fun/competitions/u-motasimfuad-the-dog-reviews-the-mailman-87608f85)).

## What it is

A program that writes one funny one-line review a dog gives the mailman to
`entry.txt`. The line:

> He brings the vet's letters. Never a bone. And he still expects a wag. Traitor.

The joke is the dog's side of the visit: the mailman delivers letters from the
vet — the dog's worst enemy — and never a bone, yet still expects a wag. The
verdict at the end, "Traitor.", is the turn.

## How to run

```sh
python3 main.py
```

Writes `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Python 3.13 standard library only; deterministic, no network, no input files.

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.txt /tmp/out2/entry.txt   # byte-identical
wc -c /tmp/out1/entry.txt                      # 79 characters + newline
```

The output is exactly one line, 79 characters, valid UTF-8.
