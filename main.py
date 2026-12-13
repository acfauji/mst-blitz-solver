"""Minimum spanning tree total weight (Kruskal over packed edges).

Reads the graph from $MAKEFUN_INPUT_DIR/<id>.in (default /input/<id>.in) and
writes the answer to $MAKEFUN_OUTPUT_DIR/<id>.out (default /output/<id>.out).

Edge packing: (w << 34) | (u << 17) | v with n <= 50,000 < 2**17, so u and v
fit in 17 bits each and one plain list.sort() orders every edge by weight; the
weight comes back as e >> 34 because no other bits sit above it.  Loops
(u == v) need no filtering: union-find refuses them by itself.
"""
import os


def solve(n, toks):
    # the tokens after the header, converted and packed three at a time
    it = map(int, toks)
    next(it)
    next(it)
    edges = [(w << 34) | (u << 17) | v for u, v, w in zip(it, it, it)]
    edges.sort()                   # orders by weight (then by u, then v)

    parent = [-1] * n              # root: -(component size), else its parent
    total = 0
    need = n - 1
    merged = 0
    for e in edges:
        a = e & 131071
        while True:
            q = parent[a]
            if q < 0:
                break
            g = parent[q]
            if g < 0:
                a = q
                break
            parent[a] = g          # path halving
            a = g
        b = (e >> 17) & 131071
        while True:
            q = parent[b]
            if q < 0:
                break
            g = parent[q]
            if g < 0:
                b = q
                break
            parent[b] = g
            b = g
        if a != b:
            if parent[a] > parent[b]:      # weigh by size: bigger set at a
                a, b = b, a
            parent[a] += parent[b]
            parent[b] = a
            total += e >> 34
            merged += 1
            if merged == need:
                return total
    return -1


def main():
    idir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    odir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(idir)[0]
    with open(os.path.join(idir, name), "rb") as f:
        toks = f.read().split()

    n = int(toks[0])
    m = int(toks[1])
    if n == 1:
        answer = 0
    elif m < n - 1:                # too few edges to join n vertices
        answer = -1
    else:
        answer = solve(n, toks)

    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(odir, stem + ".out"), "wb") as f:
        f.write(b"%d\n" % answer)


main()
