# Binary Search in Python — DSA learning roadmap

**8 concept/revision notebooks · 7 practice notebooks · 21 question entries.**

Start with dictionary-like sorted search, derive boundary invariants and monotone predicates, then study rotated arrays, feasibility checks and partition search. Prerequisites: Arrays, Sorting, Two Pointers and basic complexity.

## 1. Concept study order

| Order | Notebook | Skill |
|---|---|---|
| 00 | [Binary Search — from zero to logarithmic search](concepts/00_binary_search_and_python_basics.ipynb) | Indices and logarithmic elimination |
| 01 | [Exact search, lower bound, upper bound and bisect](concepts/01_exact_search_bounds_and_bisect.ipynb) | Lower and upper boundaries |
| 02 | [Binary search on answer — monotone predicates](concepts/02_monotone_predicates_and_answer_space.ipynb) | First and last feasible answers |
| 03 | [Rotated sorted arrays, duplicates and peak search](concepts/03_rotated_arrays_and_peaks.ipynb) | Rotations, duplicates and slopes |
| 04 | [Binary search in matrices and partitioned arrays](concepts/04_matrix_and_partition_search.ipynb) | Matrix indices and median partitions |
| 05 | [Feasibility checks — speed, capacity, scheduling and distance](concepts/05_feasibility_capacity_and_greedy_checks.ipynb) | Greedy feasibility proofs |
| 06 | [Advanced rank counting and approximate search](concepts/06_advanced_rank_and_continuous_search.ipynb) | Rank counting and approximate search |
| 07 | [Binary Search — detailed revision cheatsheet](concepts/07_detailed_revision_cheatsheet.ipynb) | Revision and differential checks |

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 12 |
| Strengthening | 4 |
| Advanced / prerequisites | 5 |

## 3. Connect to previous chapters

[Arrays](../../01_foundations/02_arrays/README.md) — index ranges and sorted input. [Sorting](../01_sorting/README.md) — sorting cost and ordered keys. [Two Pointers](../02_two_pointers/README.md) — safe elimination and progress. [Prefix Sum](../04_prefix_sum_difference_array/README.md) — monotonicity only when appropriate, range query alternatives.

## 4. Key concepts

Explain exact search versus lower/upper bounds, prove first/last true templates, justify midpoint progress, derive feasibility for capacity and placement, account for duplicate ambiguity, and explain median partition boundaries. State total predicate cost rather than just saying logarithmic. Follow the [five-section study standard](../../00_guide/dsa_study_format.md). Run every code cell using Python 3.10+.

[Revision](concepts/07_detailed_revision_cheatsheet.ipynb) · [Phase 02](../README.md) · Next: [Phase 03 — Data Structures](../../03_data_structures/)
