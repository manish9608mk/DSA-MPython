# Greedy & Intervals in Python — learning roadmap

**8 concept/revision notebooks · 4 practice notebooks · 13 question entries.**

Imagine scheduling as many nonoverlapping meetings as possible. Choosing the earliest finish leaves the largest remaining time. Greedy needs a proof, not just intuition: exchange an optimal first choice for the greedy choice without worsening the result, then repeat. Intervals may be closed or half-open; touching endpoints depend on the contract. Sorting creates order but costs O(n log n).

## 1. Concept study order

- [00 beginner foundations](concepts/00_beginner_foundations.ipynb)
- [01 greedy fundamentals](concepts/01_greedy_fundamentals.ipynb)
- [02 classic greedy problems](concepts/02_classic_greedy_problems.ipynb)
- [03 intervals fundamentals](concepts/03_intervals_fundamentals.ipynb)
- [04 scheduling and sweep line](concepts/04_scheduling_and_sweep_line.ipynb)
- [05 greedy with sorting](concepts/05_greedy_with_sorting.ipynb)
- [06 greedy and interval patterns](concepts/06_greedy_and_interval_patterns.ipynb)
- [99 detailed revision cheatsheet](concepts/07_detailed_revision_cheatsheet.ipynb)

## 2. Must-do — 5 questions

- [Q01 — Jump Game (LC 55)](questions/01_greedy_reachability.ipynb) — **Medium**. Maintain farthest reachable index; if current index exceeds it, no later index reachable.
- [Q02 — Jump Game II (LC 45)](questions/01_greedy_reachability.ipynb) — **Medium**. Treat reachable index ranges as BFS layers. Scan current layer to obtain farthest next-layer endpoint.
- [Q04 — Merge Intervals (LC 56)](questions/02_interval_selection.ipynb) — **Medium**. Maintain final merged interval; extend if next start<=end, otherwise append.
- [Q05 — Non-overlapping Intervals (LC 435)](questions/02_interval_selection.ipynb) — **Medium**. Keep earliest finishing compatible intervals; exchange any first chosen interval for earlier finish.

- [Q09 — Partition Labels (LC 763)](questions/04_greedy_boundaries_and_coverage.ipynb) — **Medium**. Compute last occurrence of each character.

## 3. Strengthening — 6 questions

- [Q03 — Gas Station (LC 134)](questions/01_greedy_reachability.ipynb) — **Medium**. If running tank becomes negative at i, every candidate since last reset fails by i; restart at i+1.
- [Q06 — Meeting Rooms II (LC 253)](questions/02_interval_selection.ipynb) — **Medium**. Sort start/end events; process end before start at equal times. Maximum simultaneous occupancy is necessary and sufficient.
- [Q07 — Two City Scheduling (LC 1029)](questions/03_exchange_arguments.ipynb) — **Medium**. Sort differences A-B; choose n smallest differences for A, as exchange improves any inverted pair.

- [Q10 — Valid Parenthesis String (LC 678)](questions/04_greedy_boundaries_and_coverage.ipynb) — **Medium**. DP tracks all possible nonnegative open counts after each prefix; O(n²) time O(n) space..
- [Q11 — Hand of Straights (LC 846)](questions/04_greedy_boundaries_and_coverage.ipynb) — **Medium**. Count cards; repeatedly take smallest remaining and decrement next k consecutive counts.
- [Q13 — Merge Triplets to Form Target Triplet (LC 1899)](questions/04_greedy_boundaries_and_coverage.ipynb) — **Medium**. Discard any triplet exceeding target in any coordinate: max cannot undo excess.

## 4. Advanced / prerequisites — 2 questions

- [Q08 — Candy (LC 135)](questions/03_exchange_arguments.ipynb) — **Hard**. Left-to-right increasing runs give lower bounds; right-to-left enforce opposite using max. Each child receives smallest amount satisfying both runs.

- [Q12 — Video Stitching (LC 1024)](questions/04_greedy_boundaries_and_coverage.ipynb) — **Medium**. Sort by start and extend current covered endpoint using clip with farthest end among all starts <= current.

## 5. Mastery checklist

Earliest finish maximizes count of nonoverlapping intervals; sort by start for merging; use heap or sweep for simultaneous occupancy. Prove exchange, stays-ahead or invariant. Greedy coin change fails for denominations 1,3,4 and amount 6. Distinguish strict and nonstrict comparisons.

[Practice roadmap](questions/README.md) · [Revision](concepts/07_detailed_revision_cheatsheet.ipynb) · [Phase 04](../README.md) · [Study format](../../00_guide/dsa_study_format.md)
