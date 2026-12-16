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

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 18 |
| Strengthening | 6 |
| Advanced / prerequisites | 10 |

## 3. Connect to Foundations

- [Arrays — inversion counting and selection](../../01_foundations/02_arrays/questions/12_construction_inversions_and_selection.ipynb): revisit inversion counting from merge-sort perspective.
- [Arrays — partition](../../01_foundations/02_arrays/questions/07_index_placement_and_partition.ipynb): revisit Sort Colors.
- [Hashing — frequency maps](../../01_foundations/04_hashing/README.md): count before sorting distinct keys.
- [Recursion — divide and conquer](../../01_foundations/05_recursion/README.md): derive base, split and merge complexity.

Do not memorize duplicate solutions. Study the new invariant and revisit 3Sum / 4Sum after Two Pointers.

## 4. Revision notes

Every practice question uses the [established study format](../../00_guide/dsa_study_format.md): problem understanding, baseline, meaningful improvement, recommended approach with dry run and complexity, and one English interview paragraph. All useful implementations share one code cell with assertions. Factorial and quadratic baselines are for tiny tests. Randomized bounds are expectations over random pivots; fixed seeds in examples support reproducibility, not a worst-case guarantee.

[Back to Phase 02](../README.md)

Next: [Two Pointers](../02_two_pointers/).
