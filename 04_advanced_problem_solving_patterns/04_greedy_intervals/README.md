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

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 5 |
| Strengthening | 6 |
| Advanced / prerequisites | 2 |

## 3. Key concepts

Earliest finish maximizes count of nonoverlapping intervals; sort by start for merging; use heap or sweep for simultaneous occupancy. Prove exchange, stays-ahead or invariant. Greedy coin change fails for denominations 1,3,4 and amount 6. Distinguish strict and nonstrict comparisons.

[Revision](concepts/07_detailed_revision_cheatsheet.ipynb) · [Phase 04](../README.md) · [Study format](../../00_guide/dsa_study_format.md)
