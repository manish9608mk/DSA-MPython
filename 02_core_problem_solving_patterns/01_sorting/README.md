# Sorting in Python — DSA learning roadmap

**11 concept notebooks · 9 practice notebooks · 34 selected question entries · 98 numbered implementations.**

Learn sorting from real-world ordering examples, then understand how order enables efficient problem solving. All code uses the Python standard library.

## 1. Concept study order

| Order | Notebook | What to learn |
|---|---|---|
| 00 | [sorting and python basics](concepts/00_sorting_and_python_basics.ipynb) | Real-world ordering, sorted vs sort, keys, stability, lower bound and beginner drills. |
| 01 | [elementary sorts and invariants](concepts/01_elementary_sorts_and_invariants.ipynb) | Bubble, selection, insertion, binary insertion, adaptive cost and invariants. |
| 02 | [merge sort and inversion counting](concepts/02_merge_sort_and_inversion_counting.ipynb) | Merge, recursive and iterative runs, inversion and reverse-pair counting. |
| 03 | [quicksort partition and quickselect](concepts/03_quicksort_partition_and_quickselect.ipynb) | Lomuto and Hoare concepts, Dutch national flag, randomized quicksort, bounded stack and selection. |
| 04 | [heap sort and partial order](concepts/04_heap_sort_and_partial_order.ipynb) | Array heaps, sift-down, linear heap build, heap sort and partial selection. |
| 05 | [counting radix and bucket sort](concepts/05_counting_radix_and_bucket_sort.ipynb) | Signed counting, stable record placement, radix passes, bucket distribution and maximum gap. |
| 06 | [python sorting keys stability and comparators](concepts/06_python_sorting_keys_stability_and_comparators.ipynb) | Tuple keys, stable multi-pass, custom ranking, comparators, adaptive Python sort. |
| 07 | [sort then scan and greedy patterns](concepts/07_sort_then_scan_and_greedy_patterns.ipynb) | Adjacent differences, matching, original indices, continuous arrays and H-index. |
| 08 | [interval sorting and exchange arguments](concepts/08_interval_sorting_and_exchange_arguments.ipynb) | Endpoint contracts, merge/insert, earliest-finish and covering proofs, reconstruction. |
| 09 | [advanced sorting applications](concepts/09_advanced_sorting_applications.ipynb) | Indexed merge counting, linked-list merge sort, wiggle partition and selection trade-offs. |
| 10 | [detailed revision cheatsheet](concepts/10_detailed_revision_cheatsheet.ipynb) | Algorithm comparisons, pattern decision table, mistakes, templates and self-test. |

Start with 00–01. Trace each algorithm on [4,1,3,2] before coding. Read 02–05 to learn efficient sorts and selection; use 06 for practical Python sorting. Then study 07–08 for problem-solving transformations. Read 09 after relevant prerequisites and use 10 for revision. Hoare partition, adaptive merge policies and deterministic linear selection are introductory descriptions, not full implementations.

## 2. Must-do — 18 questions

| Group | Questions in recommended order | Skill |
|---|---|---|
| Elementary algorithms (concept 00–01) | [Q01 — Sort an Array — elementary algorithms](questions/01_elementary_sorting.ipynb); [Q02 — Sort the People (LC 2418)](questions/01_elementary_sorting.ipynb); [Q03 — Height Checker (LC 1051)](questions/01_elementary_sorting.ipynb); [Q04 — Sort integers in a bounded range](questions/01_elementary_sorting.ipynb) | Compare bubble, selection and insertion invariants. Preserve paired record identity. Use bounded frequencies to compare expected order. Offset signed integer keys. |
| Custom ordering (concept 06) | [Q05 — Relative Sort Array (LC 1122)](questions/02_custom_order_and_ranking.ipynb); [Q06 — Sort Array by Increasing Frequency (LC 1636)](questions/02_custom_order_and_ranking.ipynb); [Q07 — Rank Transform of an Array (LC 1331)](questions/02_custom_order_and_ranking.ipynb); [Q08 — Largest Number (LC 179)](questions/02_custom_order_and_ranking.ipynb) | Custom rank and remaining keys. Frequency and descending tie-break. Dense ranks and compression. Prove concatenation comparator. |
| Efficient comparison sorts and partition (concept 02–04) | [Q09 — Sort an Array (LC 912) — merge sort](questions/03_efficient_sorting_and_partition.ipynb); [Q10 — Sort Colors (LC 75)](questions/03_efficient_sorting_and_partition.ipynb); [Q11 — Implement randomized three-way quicksort](questions/03_efficient_sorting_and_partition.ipynb); [Q12 — Implement heap sort](questions/03_efficient_sorting_and_partition.ipynb); [Q13 — Kth Largest Element (LC 215)](questions/04_selection_and_adjacent_order.ipynb) | Merge sorted runs. Maintain three partition regions. Control pivot and stack depth. Heap build and extraction. Select rank without full sorting. |
| Merge-based counting (concept 02) | [Q17 — Count Inversions](questions/05_merge_counting_patterns.ipynb); [Q18 — Reverse Pairs (LC 493)](questions/05_merge_counting_patterns.ipynb) | Count cross inversions. Separate reverse-pair counting from merging. |
| Adjacent scan and matching (concept 07) | [Q25 — Minimum Absolute Difference (LC 1200)](questions/07_sort_then_scan_and_greedy.ipynb); [Q26 — Assign Cookies (LC 455)](questions/07_sort_then_scan_and_greedy.ipynb) | Minimum gap lies at sorted neighbors. Match smallest adequate supply. |
| Bounded ranks (concept 05,07) | [Q32 — H-index (LC 274)](questions/08_advanced_and_cross_topic.ipynb) | Clamp frequencies to possible ranks. |

## 3. Strengthening — 6 questions

- [Q15 — Maximum Gap (LC 164)](questions/04_selection_and_adjacent_order.ipynb) — Prove cross-bucket maximum gap. Review concept 05.
- [Q19 — Count of Smaller Numbers After Self (LC 315)](questions/05_merge_counting_patterns.ipynb) — Preserve original indices. Review concept 02,09.
- [Q21 — Merge Intervals (LC 56)](questions/06_intervals_and_scheduling.ipynb) — Sort start and merge. Review concept 08.
- [Q22 — Insert Interval (LC 57)](questions/06_intervals_and_scheduling.ipynb) — Exploit already sorted disjoint input. Review concept 08.
- [Q33 — Pancake Sorting (LC 969)](questions/09_restricted_rearrangements.ipynb) — Fix suffix using allowed prefix flips. Review concept 01,03.
- [Q34 — Sort Array by Parity II (LC 922)](questions/09_restricted_rearrangements.ipynb) — Match parity with position. Review concept 01,03.

## 4. Advanced / prerequisites — 10 questions

| Prerequisite | Questions |
|---|---|
| Heap / priority queue | [Q14 — K Closest Points to Origin (LC 973)](questions/04_selection_and_adjacent_order.ipynb); [Q16 — Sort a k-displaced array](questions/04_selection_and_adjacent_order.ipynb) |
| Prefix sums | [Q20 — Count of Range Sum (LC 327)](questions/05_merge_counting_patterns.ipynb) |
| Greedy intervals | [Q23 — Non-overlapping Intervals (LC 435)](questions/06_intervals_and_scheduling.ipynb); [Q24 — Minimum Points Covering Intervals (LC 452)](questions/06_intervals_and_scheduling.ipynb); [Q31 — Queue Reconstruction by Height (LC 406)](questions/08_advanced_and_cross_topic.ipynb) |
| Two pointers / sliding window | [Q27 — Advantage Shuffle (LC 870)](questions/07_sort_then_scan_and_greedy.ipynb); [Q28 — Minimum Operations to Make Array Continuous (LC 2009)](questions/07_sort_then_scan_and_greedy.ipynb) |
| Linked list | [Q29 — Sort List (LC 148)](questions/08_advanced_and_cross_topic.ipynb) |
| Quickselect and partition | [Q30 — Wiggle Sort II (LC 324)](questions/08_advanced_and_cross_topic.ipynb) |

## 5. Connect to Foundations

- [Arrays — inversion counting and selection](../../01_foundations/02_arrays/questions/12_construction_inversions_and_selection.ipynb): revisit inversion counting from merge-sort perspective.
- [Arrays — partition](../../01_foundations/02_arrays/questions/07_index_placement_and_partition.ipynb): revisit Sort Colors.
- [Hashing — frequency maps](../../01_foundations/04_hashing/README.md): count before sorting distinct keys.
- [Recursion — divide and conquer](../../01_foundations/05_recursion/README.md): derive base, split and merge complexity.

Do not memorize duplicate solutions. Study the new invariant and revisit 3Sum / 4Sum after Two Pointers.

## 6. How to know that you understand sorting

- Can you trace elementary sorts and prove what becomes fixed?
- Can you derive merge and partition invariants, including duplicates and stability?
- Can you explain why comparison sorts require Omega(n log n) worst-case comparisons, and when bounded keys escape that lower bound?
- Can you choose between full sort, quickselect, heap and counting?
- Can you write custom tuple keys and a consistent comparator?
- Can you exploit adjacent sorted values, cross-half counts and interval ordering?
- Can you independently solve 10–15 unfamiliar variations after the 24 first-pass and strengthening questions?

Every practice question uses the [established study format](../../00_guide/dsa_study_format.md): problem understanding, baseline, meaningful improvement, recommended approach with dry run and complexity, and one English interview paragraph. All useful implementations share one code cell with assertions. Factorial and quadratic baselines are for tiny tests. Randomized bounds are expectations over random pivots; fixed seeds in examples support reproducibility, not a worst-case guarantee.

**[Full question-by-question practice checklist](questions/README.md)** · [Back to Phase 02](../README.md)

Next: [Two Pointers](../02_two_pointers/).
