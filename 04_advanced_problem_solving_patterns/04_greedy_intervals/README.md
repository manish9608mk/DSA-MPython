# Greedy & Intervals in Python — learning roadmap

**8 concept/revision notebooks · 3 practice notebooks · 8 question entries.**

Imagine scheduling as many nonoverlapping meetings as possible. Choosing the earliest finish leaves the largest remaining time. Greedy needs a proof, not just intuition: exchange an optimal first choice for the greedy choice without worsening the result, then repeat. Intervals may be closed or half-open; touching endpoints depend on the contract. Sorting creates order but costs O(n log n).

## 1. Concept study order

- [00 beginner foundations](concepts/00_beginner_foundations.ipynb)
- [01 greedy fundamentals](concepts/01_greedy_fundamentals.ipynb)
- [02 classic greedy problems](concepts/02_classic_greedy_problems.ipynb)
- [03 intervals fundamentals](concepts/03_intervals_fundamentals.ipynb)
- [04 scheduling and sweep line](concepts/04_scheduling_and_sweep_line.ipynb)
- [05 greedy with sorting](concepts/05_greedy_with_sorting.ipynb)
- [06 greedy and interval patterns](concepts/06_greedy_and_interval_patterns.ipynb)
- [99 detailed revision cheatsheet](concepts/99_detailed_revision_cheatsheet.ipynb)

## 2. Must-do questions — 4

- [Q01 — Jump Game (LC 55)](questions/01_greedy_reachability.ipynb) — **Medium**. Maintain farthest reachable index; if current index exceeds it, no later index reachable.
- [Q02 — Jump Game II (LC 45)](questions/01_greedy_reachability.ipynb) — **Medium**. Treat reachable index ranges as BFS layers. Scan current layer to obtain farthest next-layer endpoint.
- [Q04 — Merge Intervals (LC 56)](questions/02_interval_selection.ipynb) — **Medium**. Maintain final merged interval; extend if next start<=end, otherwise append.
- [Q05 — Non-overlapping Intervals (LC 435)](questions/02_interval_selection.ipynb) — **Medium**. Keep earliest finishing compatible intervals; exchange any first chosen interval for earlier finish.

## 3. Strengthening questions — 3

- [Q03 — Gas Station (LC 134)](questions/01_greedy_reachability.ipynb) — **Medium**. If running tank becomes negative at i, every candidate since last reset fails by i; restart at i+1.
- [Q06 — Meeting Rooms II (LC 253)](questions/02_interval_selection.ipynb) — **Medium**. Sort start/end events; process end before start at equal times. Maximum simultaneous occupancy is necessary and sufficient.
- [Q07 — Two City Scheduling (LC 1029)](questions/03_exchange_arguments.ipynb) — **Medium**. Sort differences A-B; choose n smallest differences for A, as exchange improves any inverted pair.

## 4. Prerequisite-based applications — 1

- [Q08 — Candy (LC 135)](questions/03_exchange_arguments.ipynb) — **Hard**. Left-to-right increasing runs give lower bounds; right-to-left enforce opposite using max. Each child receives smallest amount satisfying both runs.

## 5. Mastery checklist

Earliest finish maximizes count of nonoverlapping intervals; sort by start for merging; use heap or sweep for simultaneous occupancy. Prove exchange, stays-ahead or invariant. Greedy coin change fails for denominations 1,3,4 and amount 6. Distinguish strict and nonstrict comparisons.

[Practice roadmap](questions/README.md) · [Revision](concepts/99_detailed_revision_cheatsheet.ipynb) · [Phase 04](../README.md) · [Study format](../../00_guide/dsa_study_format.md)
