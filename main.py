"""Exact minimum spanning tree weight, built for speed.

Reads the single graph file in the input directory (/input, or
MAKEFUN_INPUT_DIR) and writes the answer to the matching .out file in
the output directory (/output, or MAKEFUN_OUTPUT_DIR).

Method: Kruskal. The whole file is parsed with one C-level
map(int, bytes.split()), edges are assembled as (weight, u, v) tuples
by C-level slicing + zip, sorted with the built-in Timsort, then
scanned once with an iterative union-find (path halving, union by
size) that stops as soon as the tree has n - 1 edges; inputs with
fewer than n - 1 edges are rejected as disconnected before sorting.
Python ints are exact at any size, so weights up to 2^62 - 1 and
totals past 2^63
need no special handling. Loops and repeated edges are harmless: a
loop's endpoints always share a root, and Kruskal simply skips the
heavier copies.
"""

import os


def solve(nums):
    n = nums[0]
    if n == 1:
        return 0
    if nums[1] < n - 1:
        return -1  # too few edges to connect n nodes; skip the sort
    # nums = [n, m, u0, v0, w0, u1, v1, w1, ...]
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    del nums  # raw ints no longer needed once edges exist
    edges.sort()
    par = list(range(n))
    sz = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru != rv:
            if sz[ru] < sz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            sz[ru] += sz[rv]
            total += w
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    answer = solve(nums)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("%d\n" % answer)


main()
