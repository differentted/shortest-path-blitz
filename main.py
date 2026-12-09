"""Shortest Path Blitz: fastest exact solver.

Input (standard input), one case:
  N M Q
  M lines: u v w   (directed edge u -> v, non-negative integer weight w)
  Q lines: s t     (query: shortest path from s to t)

Output: one line per query, the exact minimum total weight from s to t,
or -1 when t is unreachable.

Method: Dijkstra grouped by distinct source, with early exit once every
target of that source is settled. Node numbering is auto-detected:
if any id equals N the input is 1-based, otherwise 0-based.
"""

import sys
import heapq

INF = 10 ** 30


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    m = next(it)
    q = next(it)

    edges = []
    max_id = -1
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        edges.append((u, v, w))
        if u > max_id:
            max_id = u
        if v > max_id:
            max_id = v

    queries = []
    for _ in range(q):
        s = next(it)
        t = next(it)
        queries.append((s, t))
        if s > max_id:
            max_id = s
        if t > max_id:
            max_id = t

    # 1-based input shows up as an id equal to N (ids 1..N).
    one_based = max_id >= n
    if one_based:
        edges = [(u - 1, v - 1, w) for u, v, w in edges]
        queries = [(s - 1, t - 1) for s, t in queries]

    adj = [[] for _ in range(n)]
    radj = [[] for _ in range(n)]
    for u, v, w in edges:
        if 0 <= u < n and 0 <= v < n:
            adj[u].append((v, w))
            radj[v].append((u, w))

    # Group queries by source so each distinct source runs Dijkstra once.
    # If there are fewer distinct targets than sources, run Dijkstra
    # backwards from each distinct target on the reversed graph instead.
    sources = {s for s, _ in queries if 0 <= s < n}
    targets_all = {t for _, t in queries if 0 <= t < n}
    reverse = len(targets_all) < len(sources)

    if reverse:
        by_key = {}
        for qi, (s, t) in enumerate(queries):
            by_key.setdefault(t, []).append((qi, s))
        graph = radj
    else:
        by_key = {}
        for qi, (s, t) in enumerate(queries):
            by_key.setdefault(s, []).append((qi, t))
        graph = adj

    answers = [-1] * q
    dist = [INF] * n
    seen = [0] * n
    is_target = [0] * n
    stamp = 0
    heappush = heapq.heappush
    heappop = heapq.heappop

    for key, qlist in by_key.items():
        if not (0 <= key < n):
            continue
        stamp += 1
        for _, other in qlist:
            if 0 <= other < n:
                is_target[other] = stamp
        dist[key] = 0
        seen[key] = stamp
        heap = [(0, key)]
        remaining = len({other for _, other in qlist if 0 <= other < n})
        while heap and remaining:
            d, u = heappop(heap)
            if seen[u] != stamp or d != dist[u]:
                continue
            if is_target[u] == stamp:
                remaining -= 1
                if not remaining:
                    break
            for v, w in graph[u]:
                nd = d + w
                if seen[v] != stamp or nd < dist[v]:
                    seen[v] = stamp
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for qi, other in qlist:
            if 0 <= other < n and seen[other] == stamp and dist[other] != INF:
                answers[qi] = dist[other]
            elif key == other and 0 <= key < n:
                answers[qi] = 0
            else:
                answers[qi] = -1

    sys.stdout.write("\n".join(str(a) for a in answers) + ("\n" if answers else ""))


if __name__ == "__main__":
    solve()
