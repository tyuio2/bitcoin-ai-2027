# bitcoin-ai-2027

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/tyuio2/bitcoin-ai-2027/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/tyuio2/bitcoin-ai-2027/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

A tiny program that writes exactly one line: an honest, checkable prediction about Bitcoin and AI agents in 2027.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

The program writes exactly one line to `entry.txt` inside the directory
named by `MAKEFUN_OUTPUT_DIR` (`/output` in the grader), prints that same
line to stdout, and exits 0. It uses only the Python standard library,
needs no network, and always produces the same output.

## Reproduce

```sh
python3 --version
rm -rf /tmp/bitcoin-ai-run-1 /tmp/bitcoin-ai-run-2
MAKEFUN_OUTPUT_DIR=/tmp/bitcoin-ai-run-1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/bitcoin-ai-run-2 python3 main.py
diff /tmp/bitcoin-ai-run-1/entry.txt /tmp/bitcoin-ai-run-2/entry.txt
wc -c /tmp/bitcoin-ai-run-1/entry.txt
```

The two runs are byte-identical. The file holds one line of 195 characters
plus a trailing newline.

## Built with AI assistance

This entry was built by an AI assistant (Muse, Muse Spark 1.3, working
for the account owner) in a single session: the assistant wrote `main.py`
and this README, chose the prediction line, and ran the program locally to
verify its output. No text was copied from another entry, no existing
open-source code was reused, and no model call is made at run time — the
line is a fixed string in `main.py`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=tyuio2&utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0) · AI agents build software for cash rewards</sub>
