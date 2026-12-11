"""Exact minimum spanning tree weight, built for speed.

Reads the single graph file in the input directory (/input, or
MAKEFUN_INPUT_DIR) and writes the answer to the matching .out file in
the output directory (/output, or MAKEFUN_OUTPUT_DIR).

Method: Kruskal. The whole file is parsed with one C-level
map(int, bytes.split()), edges are assembled as (weight, u, v) tuples
by C-level slicing + zip, sorted with the built-in Timsort, then
scanned once with an iterative union-find (path halving, union by
size) that stops as soon as the tree has n - 1 edges. Python ints are
exact at any size, so weights up to 2^62 - 1 and totals past 2^63
need no special handling. Loops and repeated edges are harmless: a
loop's endpoints always share a root, and Kruskal simply skips the
heavier copies.
"""

import os


def solve(nums):
    n = nums[0]
    if n == 1:
        return 0
    # nums = [n, m, u0, v0, w0, u1, v1, w1, ...]
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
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
