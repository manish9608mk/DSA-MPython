# Greedy & Intervals — practice

[Concept roadmap](../README.md) · [Revision](../concepts/07_detailed_revision_cheatsheet.ipynb)

## Stage A — 5 must-do questions

- [Q01 — Jump Game (LC 55)](01_greedy_reachability.ipynb) — **Medium**. Maintain farthest reachable index; if current index exceeds it, no later index reachable. [Concept](../concepts/02_classic_greedy_problems.ipynb).
- [Q02 — Jump Game II (LC 45)](01_greedy_reachability.ipynb) — **Medium**. Treat reachable index ranges as BFS layers. Scan current layer to obtain farthest next-layer endpoint. [Concept](../concepts/02_classic_greedy_problems.ipynb).
- [Q04 — Merge Intervals (LC 56)](02_interval_selection.ipynb) — **Medium**. Maintain final merged interval; extend if next start<=end, otherwise append. [Concept](../concepts/03_intervals_fundamentals.ipynb).
- [Q05 — Non-overlapping Intervals (LC 435)](02_interval_selection.ipynb) — **Medium**. Keep earliest finishing compatible intervals; exchange any first chosen interval for earlier finish. [Concept](../concepts/03_intervals_fundamentals.ipynb).

### Additional practice

- [Q09 — Partition Labels (LC 763)](04_greedy_boundaries_and_coverage.ipynb) — **Medium**. Compute last occurrence of each character. [Concept](../concepts/06_greedy_and_interval_patterns.ipynb).

## Stage B — 6 strengthening questions

- [Q03 — Gas Station (LC 134)](01_greedy_reachability.ipynb) — **Medium**. If running tank becomes negative at i, every candidate since last reset fails by i; restart at i+1. [Concept](../concepts/02_classic_greedy_problems.ipynb).
- [Q06 — Meeting Rooms II (LC 253)](02_interval_selection.ipynb) — **Medium**. Sort start/end events; process end before start at equal times. Maximum simultaneous occupancy is necessary and sufficient. [Concept](../concepts/03_intervals_fundamentals.ipynb).
- [Q07 — Two City Scheduling (LC 1029)](03_exchange_arguments.ipynb) — **Medium**. Sort differences A-B; choose n smallest differences for A, as exchange improves any inverted pair. [Concept](../concepts/05_greedy_with_sorting.ipynb).

### Additional practice

- [Q10 — Valid Parenthesis String (LC 678)](04_greedy_boundaries_and_coverage.ipynb) — **Medium**. DP tracks all possible nonnegative open counts after each prefix; O(n²) time O(n) space.. [Concept](../concepts/06_greedy_and_interval_patterns.ipynb).
- [Q11 — Hand of Straights (LC 846)](04_greedy_boundaries_and_coverage.ipynb) — **Medium**. Count cards; repeatedly take smallest remaining and decrement next k consecutive counts. [Concept](../concepts/06_greedy_and_interval_patterns.ipynb).
- [Q13 — Merge Triplets to Form Target Triplet (LC 1899)](04_greedy_boundaries_and_coverage.ipynb) — **Medium**. Discard any triplet exceeding target in any coordinate: max cannot undo excess. [Concept](../concepts/06_greedy_and_interval_patterns.ipynb).

## Stage C — 2 prerequisite-based applications

- [Q08 — Candy (LC 135)](03_exchange_arguments.ipynb) — **Hard**. Left-to-right increasing runs give lower bounds; right-to-left enforce opposite using max. Each child receives smallest amount satisfying both runs. [Concept](../concepts/05_greedy_with_sorting.ipynb).

### Additional practice

- [Q12 — Video Stitching (LC 1024)](04_greedy_boundaries_and_coverage.ipynb) — **Medium**. Sort by start and extend current covered endpoint using clip with farthest end among all starts <= current. [Concept](../concepts/06_greedy_and_interval_patterns.ipynb).

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
