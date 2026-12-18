import sys

# Exact TSP (minimum round-trip tour from city 0) for N <= 16.
# Held-Karp bitmask DP over the N-1 non-start cities, flat DP table,
# plus a heuristic upper bound used only to prune partial tours that
# can no longer beat it (all weights are non-negative, so a partial
# cost >= best known complete tour can never improve the answer).

_masks_cache = {}


def masks_for(m):
    cached = _masks_cache.get(m)
    if cached is not None:
        return cached
    size = 1 << m
    present = [()] * size
    absent = [()] * size
    for mask in range(size):
        present[mask] = tuple(i for i in range(m) if mask >> i & 1)
        absent[mask] = tuple(i for i in range(m) if not mask >> i & 1)
    cached = (present, absent)
    _masks_cache[m] = cached
    return cached


def heuristic_bound(d, n):
    """Best complete tour found by nearest-neighbour from every second
    city, improved by pairwise swaps. Always a valid tour cost."""
    best = None
    cities = list(range(1, n))
    for first in cities:
        tour = [0, first]
        rest = set(cities)
        rest.discard(first)
        while rest:
            last = tour[-1]
            row = d[last]
            nxt = min(rest, key=row.__getitem__)
            tour.append(nxt)
            rest.discard(nxt)
        # Swap improvement (full re-evaluation; n <= 16 so this is cheap
        # and correct for asymmetric matrices too).
        def cost(t):
            total = 0
            for a, b in zip(t, t[1:]):
                total += d[a][b]
            return total + d[t[-1]][0]

        cur = cost(tour)
        improved = True
        while improved:
            improved = False
            for i in range(1, n - 1):
                for j in range(i + 1, n):
                    tour[i], tour[j] = tour[j], tour[i]
                    c = cost(tour)
                    if c < cur:
                        cur = c
                        improved = True
                    else:
                        tour[i], tour[j] = tour[j], tour[i]
        if best is None or cur < best:
            best = cur
    return best


def solve_one(d, n):
    if n <= 1:
        return 0
    if n == 2:
        return d[0][1] + d[1][0]
    m = n - 1
    # dist[i][j]: city i+1 -> city j+1; start[i]: 0 -> i+1; back[i]: i+1 -> 0
    dist = [row[1:] for row in d[1:]]
    start = d[0][1:]
    back = [row[0] for row in d[1:]]
    bound = heuristic_bound(d, n)
    present, absent = masks_for(m)
    size = 1 << m
    inf = float("inf")
    dp = [inf] * (size * m)
    for i in range(m):
        if start[i] < bound:
            dp[(1 << i) * m + i] = start[i]
    for mask in range(size):
        todo = absent[mask]
        if not todo:
            continue
        base = mask * m
        for last in present[mask]:
            cur = dp[base + last]
            if cur >= bound:  # also skips inf
                continue
            row = dist[last]
            for nxt in todo:
                val = cur + row[nxt]
                if val >= bound:
                    continue
                idx = (mask | (1 << nxt)) * m + nxt
                if val < dp[idx]:
                    dp[idx] = val
    full = (size - 1) * m
    ans = bound
    for i in range(m):
        val = dp[full + i] + back[i]
        if val < ans:
            ans = val
    return ans


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    pos = 0
    t = data[pos]
    pos += 1
    out = []
    for _ in range(t):
        if pos >= len(data):
            break
        n = data[pos]
        pos += 1
        d = []
        for _ in range(n):
            d.append(data[pos:pos + n])
            pos += n
        out.append(str(solve_one(d, n)))
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()
