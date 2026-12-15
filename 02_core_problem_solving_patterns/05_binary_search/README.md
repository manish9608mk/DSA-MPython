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

## 2. Must-do — 12 questions

- [Q01 — Binary Search (LC 704)](questions/01_exact_search_and_bounds.ipynb) — **Easy**. Maintain inclusive candidate interval; compare midpoint and discard impossible half.
- [Q02 — Search Insert Position (LC 35)](questions/01_exact_search_and_bounds.ipynb) — **Easy**. Find lower bound in [0,n]; keep midpoint if a[m]>=target.
- [Q03 — Find First and Last Position of Element in Sorted Array (LC 34)](questions/01_exact_search_and_bounds.ipynb) — **Medium**. Find lower bound and upper bound; if lower absent return [-1,-1], else [lower,upper-1].

- [Q04 — Find Smallest Letter Greater Than Target (LC 744)](questions/02_boundary_queries_and_numeric_search.ipynb) — **Easy**. bisect_right returns first strictly greater; index n wraps to zero.
- [Q05 — Sqrt(x) (LC 69)](questions/02_boundary_queries_and_numeric_search.ipynb) — **Easy**. Predicate m*m<=x is true then false. Keep feasible midpoint using upper bias.
- [Q06 — Search a 2D Matrix (LC 74)](questions/02_boundary_queries_and_numeric_search.ipynb) — **Medium**. Search flattened indices; map to row and column without a copy.
- [Q07 — First Bad Version (LC 278)](questions/02_boundary_queries_and_numeric_search.ipynb) — **Easy**. First true with inclusive hi=n guaranteed bad.

- [Q08 — Search in Rotated Sorted Array (LC 33)](questions/03_rotated_search_and_minimum.ipynb) — **Medium**. At least one half sorted. Test target against that half's endpoints and retain correct region.
- [Q09 — Find Minimum in Rotated Sorted Array (LC 153)](questions/03_rotated_search_and_minimum.ipynb) — **Medium**. Compare a[m] with a[r]. If >, minimum strictly right; else minimum at or left of m.

- [Q11 — Find Peak Element (LC 162)](questions/04_local_structure_and_peaks.ipynb) — **Medium**. If a[m]<a[m+1], a peak exists to right; otherwise a peak exists at or left of m. Keep that side.

- [Q13 — Koko Eating Bananas (LC 875)](questions/05_minimum_feasible_answer.ipynb) — **Medium**. Hours=sum(ceil(p/speed)); nonincreasing in speed. Find first speed <=h hours.
- [Q14 — Capacity To Ship Packages Within D Days (LC 1011)](questions/05_minimum_feasible_answer.ipynb) — **Medium**. Greedy minimizes days for fixed cap; feasibility nondecreasing with capacity. Find first true.

## 3. Strengthening — 4 questions

- [Q10 — Search in Rotated Sorted Array II (LC 81)](questions/03_rotated_search_and_minimum.ipynb) — **Medium**. If a[l]==a[m]==a[r] and midpoint not target, remove both boundaries. Otherwise sorted-half rule applies.

- [Q12 — Single Element in a Sorted Array (LC 540)](questions/04_local_structure_and_peaks.ipynb) — **Medium**. Force midpoint even. If a[m]==a[m+1], singleton is after pair; else at or before m.

- [Q15 — Magnetic Force Between Two Balls (LC 1552)](questions/05_minimum_feasible_answer.ipynb) — **Medium**. If distance d feasible, all smaller d feasible. Greedy earliest placement maximizes count. Binary-search last true.

- [Q21 — Minimum Number of Days to Make m Bouquets (LC 1482)](questions/07_rank_and_feasibility_extensions.ipynb) — **Medium**. For a day d, greedily consume each run of k bloomed flowers and reset count on unbloomed cells.

## 4. Advanced / prerequisites — 5 questions

- [Q16 — Split Array Largest Sum (LC 410)](questions/06_partition_and_rank_applications.ipynb) — **Hard**. For candidate cap, greedy minimum groups <=k implies feasible: split further if needed without raising maximum. First true over [max,sum].
- [Q17 — Kth Smallest Element in a Sorted Matrix (LC 378)](questions/06_partition_and_rank_applications.ipynb) — **Medium**. Count entries <=mid in O(R+C) by staircase. First value with count>=k is kth order statistic.
- [Q18 — Median of Two Sorted Arrays (LC 4)](questions/06_partition_and_rank_applications.ipynb) — **Hard**. Partition shorter array: i+j=(m+n+1)//2. Valid if both left boundaries <= opposite right boundaries. Move i based on failed inequality.

- [Q19 — Find K-th Smallest Pair Distance (LC 719)](questions/07_rank_and_feasibility_extensions.ipynb) — **Hard**. Sort values, binary search minimum distance d with at least k pairs of distance<=d.
- [Q20 — Kth Smallest Number in Multiplication Table (LC 668)](questions/07_rank_and_feasibility_extensions.ipynb) — **Hard**. For threshold x, row i contributes min(n,x//i) entries <=x.

## 5. Connect to previous chapters

[Arrays](../../01_foundations/02_arrays/README.md) — index ranges and sorted input. [Sorting](../01_sorting/README.md) — sorting cost and ordered keys. [Two Pointers](../02_two_pointers/README.md) — safe elimination and progress. [Prefix Sum](../04_prefix_sum_difference_array/README.md) — monotonicity only when appropriate, range query alternatives.

## 6. Mastery checklist

Explain exact search versus lower/upper bounds, prove first/last true templates, justify midpoint progress, derive feasibility for capacity and placement, account for duplicate ambiguity, and explain median partition boundaries. State total predicate cost rather than just saying logarithmic. Follow the [five-section study standard](../../00_guide/dsa_study_format.md). Run every code cell using Python 3.10+.

[Full practice roadmap](questions/README.md) · [Revision](concepts/07_detailed_revision_cheatsheet.ipynb) · [Phase 02](../README.md) · Next: [Phase 03 — Data Structures](../../03_data_structures/)
