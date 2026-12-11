# MST Blitz — Fastest Exact Solver

![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)
![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/anissa1881/mst-blitz-entry/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/anissa1881/mst-blitz-entry/reward.svg)

Entry for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

`main.py` (Python 3.13, standard library only) reads the single graph
file in `/input` — first line `n m`, then `m` lines of `u v w` with
0-based endpoints and weights below 2^62 — and writes the exact total
weight of a minimum spanning tree (or `-1` when the graph is not
connected) to the matching file in `/output`.

## How it stays fast

- One C-level parse: `list(map(int, data.split()))` over the raw bytes.
- Edges built as `(weight, u, v)` tuples by C-level slicing and `zip`,
  then ordered by the built-in Timsort — no Python-level edge loop
  before the scan.
- A single Kruskal scan with an iterative union-find (path halving,
  union by size) that stops the moment the tree has `n - 1` edges, so
  dense graphs never pay to inspect their heavy tail.
- Python integers are exact at any size, so totals past 2^63 print in
  full with no big-int library and no floating point anywhere.

Loops, repeated edges, equal weights, a single vertex, and
disconnected graphs are all handled by the same code path.
