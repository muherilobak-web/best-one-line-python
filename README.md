# Best One Line of Python

One line of Python that turns a flat alternating key/value list into a dict, by zipping a single iterator with itself.

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/muherilobak-web/best-one-line-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/muherilobak-web/best-one-line-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

## Run

```sh
python3 main.py
```

This writes the one-liner to `output/entry.txt`. The line itself:

```python
print(dict(zip(it:=iter(['a', 1, 'b', 2, 'c', 3]), it)))
```

Running it prints `{'a': 1, 'b': 2, 'c': 3}`.

## How it works

`zip` pulls one item from each argument in turn. When both arguments are the same iterator, the pulls land in sequence, so consecutive items become `(key, value)` pairs — and `dict` turns those pairs into a dictionary. The walrus operator holds the iterator in a single variable, so the whole idea fits in one line. Python 3.13, standard library only, no network, no clock, no randomness, no file reads.

## License

MIT — see [LICENSE](LICENSE).
