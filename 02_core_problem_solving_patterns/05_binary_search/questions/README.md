# Binary Search — practice

[Concept roadmap](../README.md) · [Revision](../concepts/07_detailed_revision_cheatsheet.ipynb)

First state the search domain and invariant, then prove each elimination or the feasibility predicate. Attempt independently and run the shared tests.

## Stage A — 12 must-do questions

### Exact search and insertion boundaries

- [Q01 — Binary Search (LC 704)](01_exact_search_and_bounds.ipynb) — **Easy**. Maintain inclusive candidate interval; compare midpoint and discard impossible half. Read [concept 00](../concepts/00_binary_search_and_python_basics.ipynb).
- [Q02 — Search Insert Position (LC 35)](01_exact_search_and_bounds.ipynb) — **Easy**. Find lower bound in [0,n]; keep midpoint if a[m]>=target. Read [concept 01](../concepts/01_exact_search_bounds_and_bisect.ipynb).
- [Q03 — Find First and Last Position of Element in Sorted Array (LC 34)](01_exact_search_and_bounds.ipynb) — **Medium**. Find lower bound and upper bound; if lower absent return [-1,-1], else [lower,upper-1]. Read [concept 01](../concepts/01_exact_search_bounds_and_bisect.ipynb).

### Boundary queries and numeric monotonicity

- [Q04 — Find Smallest Letter Greater Than Target (LC 744)](02_boundary_queries_and_numeric_search.ipynb) — **Easy**. bisect_right returns first strictly greater; index n wraps to zero. Read [concept 01](../concepts/01_exact_search_bounds_and_bisect.ipynb).
- [Q05 — Sqrt(x) (LC 69)](02_boundary_queries_and_numeric_search.ipynb) — **Easy**. Predicate m*m<=x is true then false. Keep feasible midpoint using upper bias. Read [concept 02](../concepts/02_monotone_predicates_and_answer_space.ipynb).
- [Q06 — Search a 2D Matrix (LC 74)](02_boundary_queries_and_numeric_search.ipynb) — **Medium**. Search flattened indices; map to row and column without a copy. Read [concept 04](../concepts/04_matrix_and_partition_search.ipynb).
- [Q07 — First Bad Version (LC 278)](02_boundary_queries_and_numeric_search.ipynb) — **Easy**. First true with inclusive hi=n guaranteed bad. Read [concept 02](../concepts/02_monotone_predicates_and_answer_space.ipynb).

### Rotated arrays and duplicate ambiguity

- [Q08 — Search in Rotated Sorted Array (LC 33)](03_rotated_search_and_minimum.ipynb) — **Medium**. At least one half sorted. Test target against that half's endpoints and retain correct region. Read [concept 03](../concepts/03_rotated_arrays_and_peaks.ipynb).
- [Q09 — Find Minimum in Rotated Sorted Array (LC 153)](03_rotated_search_and_minimum.ipynb) — **Medium**. Compare a[m] with a[r]. If >, minimum strictly right; else minimum at or left of m. Read [concept 03](../concepts/03_rotated_arrays_and_peaks.ipynb).

### Local structure, peaks and paired elements

- [Q11 — Find Peak Element (LC 162)](04_local_structure_and_peaks.ipynb) — **Medium**. If a[m]<a[m+1], a peak exists to right; otherwise a peak exists at or left of m. Keep that side. Read [concept 03](../concepts/03_rotated_arrays_and_peaks.ipynb).

### Minimum feasible integer answer

- [Q13 — Koko Eating Bananas (LC 875)](05_minimum_feasible_answer.ipynb) — **Medium**. Hours=sum(ceil(p/speed)); nonincreasing in speed. Find first speed <=h hours. Read [concept 05](../concepts/05_feasibility_capacity_and_greedy_checks.ipynb).
- [Q14 — Capacity To Ship Packages Within D Days (LC 1011)](05_minimum_feasible_answer.ipynb) — **Medium**. Greedy minimizes days for fixed cap; feasibility nondecreasing with capacity. Find first true. Read [concept 05](../concepts/05_feasibility_capacity_and_greedy_checks.ipynb).

## Stage B — 4 strengthening questions

### Rotated arrays and duplicate ambiguity

- [Q10 — Search in Rotated Sorted Array II (LC 81)](03_rotated_search_and_minimum.ipynb) — **Medium**. If a[l]==a[m]==a[r] and midpoint not target, remove both boundaries. Otherwise sorted-half rule applies. Read [concept 03](../concepts/03_rotated_arrays_and_peaks.ipynb).

### Local structure, peaks and paired elements

- [Q12 — Single Element in a Sorted Array (LC 540)](04_local_structure_and_peaks.ipynb) — **Medium**. Force midpoint even. If a[m]==a[m+1], singleton is after pair; else at or before m. Read [concept 03](../concepts/03_rotated_arrays_and_peaks.ipynb).

### Minimum feasible integer answer

- [Q15 — Magnetic Force Between Two Balls (LC 1552)](05_minimum_feasible_answer.ipynb) — **Medium**. If distance d feasible, all smaller d feasible. Greedy earliest placement maximizes count. Binary-search last true. Read [concept 05](../concepts/05_feasibility_capacity_and_greedy_checks.ipynb).

### Additional practice

- [Q21 — Minimum Number of Days to Make m Bouquets (LC 1482)](07_rank_and_feasibility_extensions.ipynb) — **Medium**. For a day d, greedily consume each run of k bloomed flowers and reset count on unbloomed cells. [Concept](../concepts/05_feasibility_capacity_and_greedy_checks.ipynb).

## Stage C — 5 prerequisite-based applications

### Partition minimax and value-rank search

- [Q16 — Split Array Largest Sum (LC 410)](06_partition_and_rank_applications.ipynb) — **Hard**. For candidate cap, greedy minimum groups <=k implies feasible: split further if needed without raising maximum. First true over [max,sum]. Read [concept 05](../concepts/05_feasibility_capacity_and_greedy_checks.ipynb).
- [Q17 — Kth Smallest Element in a Sorted Matrix (LC 378)](06_partition_and_rank_applications.ipynb) — **Medium**. Count entries <=mid in O(R+C) by staircase. First value with count>=k is kth order statistic. Read [concept 06](../concepts/06_advanced_rank_and_continuous_search.ipynb).
- [Q18 — Median of Two Sorted Arrays (LC 4)](06_partition_and_rank_applications.ipynb) — **Hard**. Partition shorter array: i+j=(m+n+1)//2. Valid if both left boundaries <= opposite right boundaries. Move i based on failed inequality. Read [concept 04](../concepts/04_matrix_and_partition_search.ipynb).

### Additional practice

- [Q19 — Find K-th Smallest Pair Distance (LC 719)](07_rank_and_feasibility_extensions.ipynb) — **Hard**. Sort values, binary search minimum distance d with at least k pairs of distance<=d. [Concept](../concepts/06_advanced_rank_and_continuous_search.ipynb).
- [Q20 — Kth Smallest Number in Multiplication Table (LC 668)](07_rank_and_feasibility_extensions.ipynb) — **Hard**. For threshold x, row i contributes min(n,x//i) entries <=x. [Concept](../concepts/06_advanced_rank_and_continuous_search.ipynb).

[Study standard](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
