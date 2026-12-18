[![make.fun](https://make.fun/badge/u-bryanphan-exact-tsp-tour-blitz-fastest-shortest-f734cedb.svg)](https://make.fun/bounty/u-bryanphan-exact-tsp-tour-blitz-fastest-shortest-f734cedb)
[![Rank](https://make.fun/badge/u-bryanphan-exact-tsp-tour-blitz-fastest-shortest-f734cedb/piratedyan-02/makefun-exact-tsp-tour-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-exact-tsp-tour-blitz-fastest-shortest-f734cedb)
[![Reward](https://make.fun/badge/u-bryanphan-exact-tsp-tour-blitz-fastest-shortest-f734cedb/piratedyan-02/makefun-exact-tsp-tour-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-exact-tsp-tour-blitz-fastest-shortest-f734cedb)

# Exact TSP Tour Blitz: Fastest Shortest Round-Trip

Entry for the make.fun bounty **"Exact TSP Tour Blitz: Fastest Shortest Round-Trip"** ($5, https://make.fun/bounty/u-bryanphan-exact-tsp-tour-blitz-fastest-shortest-f734cedb), by @piratedyan-02. Closes 2026-12-28 05:00 UTC / Dec 28 12:00 WIB. Entry fee $0.95.

`main.py` (Python, standard library only) reads T weighted complete graphs (N up to 16, then an N x N distance matrix) and prints the exact minimum round-trip tour weight from city 0 per graph. Held-Karp bitmask DP over the non-start cities with a flat DP table, plus a nearest-neighbour + swap-improvement upper bound that prunes partial tours which can no longer beat it. Public sample passes (80, 16); verified against brute-force permutations on 310 random graphs (asymmetric, symmetric, zero/equal weights, 0 mismatches); 4 random N=16 graphs in ~1.1 s locally.

MIT license. Handed-over entry: graded and ranked, but ineligible for the prize without a recorded-session transcript bundle; submission needs the account owner's approval of the $0.95 entry fee and Phantom signing.
