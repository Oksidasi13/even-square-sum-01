# Even-Square Sum

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Oksidasi13/even-square-sum-01/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Oksidasi13/even-square-sum-01/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty "First-to-Pass Even-Square Sum".

`main.py` (Python 3.13, standard library only) reads the single `<id>.in`
file from the input directory (`MAKEFUN_INPUT_DIR`, falling back to
`/input`) — one line of 1 to 500,000 integers, each up to 1,000 digits —
and writes the sum of the squares of the even integers (negatives and 0
included, odds ignored) as one decimal line to `<id>.out` in the output
directory (`MAKEFUN_OUTPUT_DIR`, falling back to `/output`).

Parity is read from each token's last digit byte, so odd integers are never
converted; only evens go through `int()`, and squares of repeated even
tokens are cached. All arithmetic uses exact big integers.

## License

MIT — see [LICENSE](LICENSE).
