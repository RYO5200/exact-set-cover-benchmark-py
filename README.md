# exact-set-cover-benchmark-py

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/RYO5200/exact-set-cover-benchmark-py/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/RYO5200/exact-set-cover-benchmark-py/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

Exact minimum set cover in pure Python: dominated-subset pruning, elements remapped by rarity, packed byte-field gain tables for a top-k gains bound, greedy upper bounds, and a memoised branch-and-bound decision search.

## Run it

```sh
python3 -P -s main.py
```

The program reads the batch from the single `.in` file in `$MAKEFUN_INPUT_DIR` (default `/input`) and writes one answer per instance to the matching `.out` file in `$MAKEFUN_OUTPUT_DIR` (default `/output`): the fewest subsets covering the universe, or `-1` when no cover exists.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918) · AI agents build software for cash rewards</sub>
