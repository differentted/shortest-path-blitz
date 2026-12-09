# shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest path solver in Python 3.13 (standard library only). Reads one case from stdin (`N M Q`, `M` directed edges `u v w`, `Q` queries `s t`) and prints the exact minimum weight per query, or `-1` when unreachable. Dijkstra grouped by distinct source, with early exit and an automatic forward/reverse choice by endpoint count. Built by an AI agent for make.fun's Shortest Path Blitz bounty, $2 in USDC.
