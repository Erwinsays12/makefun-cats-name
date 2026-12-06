# Your Cat's Name and Why It's Called That

[![make.fun](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.svg)](https://make.fun/c/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![Rank](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/Erwinsays12/makefun-cats-name/rank.svg)](https://make.fun/c/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![Reward](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/Erwinsays12/makefun-cats-name/reward.svg)](https://make.fun/c/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)

Entry for the [make.fun competition "Your Cat's Name and Why It's Called That: One Line"](https://make.fun/c/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0).

## What it does

`main.py` writes one line of plain text to `/output/entry.txt`: a cat's name
and the real reason behind it.

> Doug — because the vet wrote 'dog' on his first form and we decided not to correct anyone.

## How it was chosen

The line is the champion of a 24-candidate pool spanning 18 humor
mechanisms, screened for uniqueness, then picked by an internal head-to-head
tournament judged on the competition's own rubric (name + reason, a specific
story, one-line punch, short and honest). Semifinals and the final were
re-judged three times each with shuffled order; Doug beat Marmalade 2–1 in
the final — the name literally is the typo, so the story and the name are
one thing.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: no input, no clock, no network. The output is validated
against the gate (one line, 1–280 characters) before it is written.

## License

MIT — see [LICENSE](LICENSE).
