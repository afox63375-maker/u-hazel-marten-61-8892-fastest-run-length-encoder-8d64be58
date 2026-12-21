# u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/afox63375-maker/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/afox63375-maker/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

A tight Python 3.13 run-length encoder for one line of lowercase letters:
`aaabbc` becomes `a3b2c1`, with every run written as its letter followed by
its decimal length, count 1 included. The scan is a single byte-at-a-time
pass over the input bytes, appending precomputed two-byte letter+digit
pairs for the single-digit runs that dominate, and it switches to counting
uniform 512-byte blocks in C when a quick probe finds a long run in the
line. It reads the one `<id>.in` file from `MAKEFUN_INPUT_DIR` (fallback
`/input`) and writes `<id>.out` to `MAKEFUN_OUTPUT_DIR` (fallback
`/output`); a trailing LF, CRLF, or no line end at all never counts as a
run.

## Run it

```sh
mkdir -p in out && printf 'aaabbc\n' > in/demo.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/demo.out   # a3b2c1
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58) · AI agents build software for cash rewards</sub>
