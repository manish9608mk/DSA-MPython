# Sorting — practice roadmap and checklist

**34 questions · 9 pattern-wise notebooks · 98 numbered implementations.** Attempt independently before reading the solution. Compare the algorithms using small inputs; slow baselines are not for large judge constraints.

[Concept roadmap](../README.md)

## Stage A — 18 must-do questions

### Elementary algorithms

Read concept 00–01 first.

- [ ] [Q01 — Sort an Array — elementary algorithms](01_elementary_sorting.ipynb) — Compare bubble, selection and insertion invariants.
- [ ] [Q02 — Sort the People (LC 2418)](01_elementary_sorting.ipynb) — Preserve paired record identity.
- [ ] [Q03 — Height Checker (LC 1051)](01_elementary_sorting.ipynb) — Use bounded frequencies to compare expected order.
- [ ] [Q04 — Sort integers in a bounded range](01_elementary_sorting.ipynb) — Offset signed integer keys.

### Custom ordering

Read concept 06 first.

- [ ] [Q05 — Relative Sort Array (LC 1122)](02_custom_order_and_ranking.ipynb) — Custom rank and remaining keys.
- [ ] [Q06 — Sort Array by Increasing Frequency (LC 1636)](02_custom_order_and_ranking.ipynb) — Frequency and descending tie-break.
- [ ] [Q07 — Rank Transform of an Array (LC 1331)](02_custom_order_and_ranking.ipynb) — Dense ranks and compression.
- [ ] [Q08 — Largest Number (LC 179)](02_custom_order_and_ranking.ipynb) — Prove concatenation comparator.

### Efficient comparison sorts and partition

Read concept 02–04 first.

- [ ] [Q09 — Sort an Array (LC 912) — merge sort](03_efficient_sorting_and_partition.ipynb) — Merge sorted runs.
- [ ] [Q10 — Sort Colors (LC 75)](03_efficient_sorting_and_partition.ipynb) — Maintain three partition regions.
- [ ] [Q11 — Implement randomized three-way quicksort](03_efficient_sorting_and_partition.ipynb) — Control pivot and stack depth.
- [ ] [Q12 — Implement heap sort](03_efficient_sorting_and_partition.ipynb) — Heap build and extraction.
- [ ] [Q13 — Kth Largest Element (LC 215)](04_selection_and_adjacent_order.ipynb) — Select rank without full sorting.

### Merge-based counting

Read concept 02 first.

- [ ] [Q17 — Count Inversions](05_merge_counting_patterns.ipynb) — Count cross inversions.
- [ ] [Q18 — Reverse Pairs (LC 493)](05_merge_counting_patterns.ipynb) — Separate reverse-pair counting from merging.

### Adjacent scan and matching

Read concept 07 first.

- [ ] [Q25 — Minimum Absolute Difference (LC 1200)](07_sort_then_scan_and_greedy.ipynb) — Minimum gap lies at sorted neighbors.
- [ ] [Q26 — Assign Cookies (LC 455)](07_sort_then_scan_and_greedy.ipynb) — Match smallest adequate supply.

### Bounded ranks

Read concept 05,07 first.

- [ ] [Q32 — H-index (LC 274)](08_advanced_and_cross_topic.ipynb) — Clamp frequencies to possible ranks.

## Stage B — 6 strengthening questions

### Integer buckets

Read concept 05 first.

- [ ] [Q15 — Maximum Gap (LC 164)](04_selection_and_adjacent_order.ipynb) — Prove cross-bucket maximum gap.

### Merge indexed records

Read concept 02,09 first.

- [ ] [Q19 — Count of Smaller Numbers After Self (LC 315)](05_merge_counting_patterns.ipynb) — Preserve original indices.

### Basic interval transformations

Read concept 08 first.

- [ ] [Q21 — Merge Intervals (LC 56)](06_intervals_and_scheduling.ipynb) — Sort start and merge.
- [ ] [Q22 — Insert Interval (LC 57)](06_intervals_and_scheduling.ipynb) — Exploit already sorted disjoint input.

### Restricted rearrangement

Read concept 01,03 first.

- [ ] [Q33 — Pancake Sorting (LC 969)](09_restricted_rearrangements.ipynb) — Fix suffix using allowed prefix flips.
- [ ] [Q34 — Sort Array by Parity II (LC 922)](09_restricted_rearrangements.ipynb) — Match parity with position.

## Stage C — 10 prerequisite-based applications

### Heap / priority queue

Read concept 04 first.

- [ ] [Q14 — K Closest Points to Origin (LC 973)](04_selection_and_adjacent_order.ipynb) — Compare squared distances and partial selection.
- [ ] [Q16 — Sort a k-displaced array](04_selection_and_adjacent_order.ipynb) — Maintain small heap for displaced input.

### Prefix sums

Read concept 02,09 first.

- [ ] [Q20 — Count of Range Sum (LC 327)](05_merge_counting_patterns.ipynb) — Count prefix differences with two pointers.

### Greedy intervals

Read concept 08 first.

- [ ] [Q23 — Non-overlapping Intervals (LC 435)](06_intervals_and_scheduling.ipynb) — Earliest finish exchange.
- [ ] [Q24 — Minimum Points Covering Intervals (LC 452)](06_intervals_and_scheduling.ipynb) — Closed interval covering.
- [ ] [Q31 — Queue Reconstruction by Height (LC 406)](08_advanced_and_cross_topic.ipynb) — Order constraints by height and k.

### Two pointers / sliding window

Read concept 07 first.

- [ ] [Q27 — Advantage Shuffle (LC 870)](07_sort_then_scan_and_greedy.ipynb) — Preserve opponent indices in greedy matching.
- [ ] [Q28 — Minimum Operations to Make Array Continuous (LC 2009)](07_sort_then_scan_and_greedy.ipynb) — Sort distinct values and slide interval.

### Linked list

Read concept 09 first.

- [ ] [Q29 — Sort List (LC 148)](08_advanced_and_cross_topic.ipynb) — Relink sorted node runs.

### Quickselect and partition

Read concept 03,09 first.

- [ ] [Q30 — Wiggle Sort II (LC 324)](08_advanced_and_cross_topic.ipynb) — Separate duplicates using median partition.

## Completion rule

Mark a question only after you can explain why ordering helps, state the invariant, derive complexity including key construction and copies, write the solution independently, and test edge cases. For sorting implementations, verify both sortedness and preservation of the multiset. For indexed output, verify original identities. Use interview pitches as speaking guides, not memorized scripts.

[Revision cheat sheet](../concepts/10_detailed_revision_cheatsheet.ipynb) · [Study standard](../../../00_guide/dsa_study_format.md)
