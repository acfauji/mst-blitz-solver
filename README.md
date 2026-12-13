# mst-blitz-fastest-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/acfauji/mst-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/acfauji/mst-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Minimum spanning tree total weight, or -1 when the graph is disconnected: one
`main.py`, Python 3.13, standard library only, no network, exact integers end
to end (the answer can pass 2^63).

## Run it

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

It reads the one `*.in` file in the input directory (the graded run mounts it
at `/input/<id>.in`, the only file there) and writes `<id>.out` into the output
directory (`/output/<id>.out`), holding one line: the total weight, or `-1`.

## How it works

1. One `read()`, one `split()`; `map(int, ...)` converts the tokens three at a
   time straight into the packer, so no intermediate list of ints is built.
   A self-loop needs no filtering: union-find rejects it on its own.
2. Each edge becomes one integer, `(w << 34) | (u << 17) | v`. n <= 50,000 <
   2^17, so u and v fit in 17 bits each and a single plain `list.sort()` orders
   the whole edge list by weight, with the weight recovered as `e >> 34`.
   Weights never touch a float, and the total is a Python int, so 2^64+ totals
   are exact.
3. Kruskal: union-find over one list (`root: -(component size)`, else parent)
   with path halving and union by size, stopping at n-1 merges. Fewer merges
   means the graph is disconnected and the answer is -1. Two cheap shortcuts
   skip the solve: `n == 1` answers 0, and `m < n-1` answers -1 without parsing
   an edge.
4. `python3 -P -s` runs are byte-identical over repeated runs.

## Measured

Wall time per run, `python3 -P -s main.py`, best of 9 runs, interpreter start
included, on the machine this was built on (Linux, Python 3.14.9 as `python3`;
the graded image is 3.13). Each case is at or above its hidden-test shape:

| case                                   | n     | m      | wall   |
|----------------------------------------|-------|--------|--------|
| dense (complete + 2000 repeats + loops)| 390   | 77,865 | 0.168s |
| many repeated weights (w in 1..3)      | 27,720| 87,120 | 0.185s |
| star + cross edges                     | 39,599| 58,079 | 0.150s |
| disconnected by one vertex             | 21,120| 60,720 | 0.162s |
| long chain + extra edges               | 49,800| 59,000 | 0.166s |
| loops and repeated edges (w ~ 2^53)    | 17,160| 46,702 | 0.125s |
| zeros and giants (answer > 2^63)       | 21,120| 60,720 | 0.140s |
| disconnected on the most vertices      | 49,800| 59,000 | 0.184s |
| near the limits                        | 50,000| 100,000| 0.254s |

Every case is inside the 1.05s smallest cap with 4x to spare. Each answer was
cross-checked against two independent solvers (tuple-sorted Kruskal with a
different union-find, and heap Prim) and against the house scorer on the public
examples (7/7, score 100).

---
<sub>Entered on [make.fun](https://make.fun/?ref=acfauji&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
