<<<<<<< HEAD
# Two Pointers — practice

[Concept roadmap](../README.md) · [Revision cheatsheet](../concepts/10_detailed_revision_cheatsheet.ipynb)
=======
# Two Pointers — Full Practice Checklist
>>>>>>> d6f0722 (two pinter)

**24 selected questions in 8 practice notebooks.** Start with Stage A, use Stage B to test transfer, and attempt Stage C after the indicated prerequisites. The Q numbers identify the existing notebook entries; the recommended learning order below intentionally differs from numerical order.

<<<<<<< HEAD
Each question contains the problem and clarifying questions, brute force, a meaningful improvement where applicable, the recommended approach with dry run and complexity, Python implementations with tests, and an interview pitch.
=======
- Q01 — Reverse a list (guided exercise)
- Q02 — Two Sum II (LC 167)
- Q03 — Squares of a Sorted Array (LC 977)
- Q04 — Reverse Vowels of a String (LC 345)
>>>>>>> d6f0722 (two pinter)

## Stage A — 15 must-do questions

<<<<<<< HEAD
### Opposite ends and safe elimination
=======
- Q05 — Remove Element (LC 27)
- Q06 — Remove Duplicates from Sorted Array II (LC 80)
- Q07 — Move Zeroes (LC 283)
>>>>>>> d6f0722 (two pinter)

Read [concept 02](../concepts/02_opposite_ends_and_sorted_search.ipynb) first.

<<<<<<< HEAD
- [Q01 — Reverse a List](01_opposite_ends.ipynb) — **Guided**. Understand pointer initialization, swapping and termination.
- [Q02 — Two Sum II — Input Array Is Sorted (LC 167)](01_opposite_ends.ipynb) — **Medium**. Prove why a whole range of pairs can be eliminated. [Problem](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/).
- [Q03 — Squares of a Sorted Array (LC 977)](01_opposite_ends.ipynb) — **Easy**. Recognize the largest absolute value at the endpoints; fill backward. [Problem](https://leetcode.com/problems/squares-of-a-sorted-array/).
- [Q04 — Reverse Vowels of a String (LC 345)](01_opposite_ends.ipynb) — **Easy**. Skip irrelevant characters without losing the invariant. [Problem](https://leetcode.com/problems/reverse-vowels-of-a-string/).
=======
- Q08 — Merge Strings Alternately (LC 1768)
- Q09 — Is Subsequence (LC 392)
- Q10 — Intersection of Two Arrays II (LC 350)
- Q11 — Interval List Intersections (LC 986)
>>>>>>> d6f0722 (two pinter)

### Reader and writer

<<<<<<< HEAD
Read [concept 03](../concepts/03_reader_writer_and_in_place_updates.ipynb) first.
=======
- Q12 — Backspace String Compare (LC 844)
- Q13 — Long Pressed Name (LC 925)
>>>>>>> d6f0722 (two pinter)

- [Q05 — Remove Element (LC 27)](02_reader_writer.ipynb) — **Easy**. Maintain the valid prefix while filtering in place. [Problem](https://leetcode.com/problems/remove-element/).
- [Q06 — Remove Duplicates from Sorted Array II (LC 80)](02_reader_writer.ipynb) — **Medium**. Generalize stable compaction to at most k occurrences. [Problem](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/).
- [Q07 — Move Zeroes (LC 283)](02_reader_writer.ipynb) — **Easy**. Preserve order and distinguish compaction from swapping. [Problem](https://leetcode.com/problems/move-zeroes/).

<<<<<<< HEAD
### Two independent sequences
=======
- Q14 — Boats to Save People (LC 881)
- Q15 — Minimize Maximum Pair Sum in Array (LC 1877)
>>>>>>> d6f0722 (two pinter)

Read [concept 04](../concepts/04_two_sequences_merge_and_matching.ipynb) first.

<<<<<<< HEAD
- [Q08 — Merge Strings Alternately (LC 1768)](03_two_sequences.ipynb) — **Easy**. Handle independent indices and leftover suffixes. [Problem](https://leetcode.com/problems/merge-strings-alternately/).
- [Q09 — Is Subsequence (LC 392)](03_two_sequences.ipynb) — **Easy**. Prove why the earliest match is safe. [Problem](https://leetcode.com/problems/is-subsequence/).
- [Q11 — Interval List Intersections (LC 986)](03_two_sequences.ipynb) — **Medium**. Compute closed overlap and advance the earlier-ending interval. [Problem](https://leetcode.com/problems/interval-list-intersections/).
=======
- Q16 — 3Sum Closest (LC 16)
- Q17 — Valid Triangle Number (LC 611)
- Q18 — Count Pairs Below Target (LC 2824)
>>>>>>> d6f0722 (two pinter)

### Reverse scanning

<<<<<<< HEAD
Read [concept 05](../concepts/05_reverse_scanning_and_runs.ipynb) first.
=======
- Q19 — Longest Mountain in Array (LC 845)
- Q20 — Shortest Unsorted Continuous Subarray (LC 581)
- Q21 — Trapping Rain Water (LC 42)
>>>>>>> d6f0722 (two pinter)

- [Q12 — Backspace String Compare (LC 844)](04_reverse_scanning.ipynb) — **Easy**. Find surviving characters without constructing the edited strings. [Problem](https://leetcode.com/problems/backspace-string-compare/).

<<<<<<< HEAD
### Greedy pairing

Read [concept 06](../concepts/06_sorting_greedy_pairing_and_exchange.ipynb) first.

- [Q14 — Boats to Save People (LC 881)](05_greedy_pairing.ipynb) — **Medium**. Prove a greedy choice with an exchange argument. [Problem](https://leetcode.com/problems/boats-to-save-people/).

### Fixed element and bulk counting

Read [concept 07](../concepts/07_k_sum_duplicates_and_bulk_counting.ipynb) first.

- [Q18 — Count Pairs Whose Sum is Less than Target (LC 2824)](06_k_sum_and_counting.ipynb) — **Easy**. Count an entire valid range using right minus left. [Problem](https://leetcode.com/problems/count-pairs-whose-sum-is-less-than-target/).
- [Q16 — 3Sum Closest (LC 16)](06_k_sum_and_counting.ipynb) — **Medium**. Fix one value and record the best distance before moving. [Problem](https://leetcode.com/problems/3sum-closest/).
- [Q17 — Valid Triangle Number (LC 611)](06_k_sum_and_counting.ipynb) — **Medium**. Fix the largest side and count valid index triples in bulk. [Problem](https://leetcode.com/problems/valid-triangle-number/).

## Stage B — 5 strengthening questions

### Matching and repeated runs

Read [concept 04](../concepts/04_two_sequences_merge_and_matching.ipynb) first. Also read [concept 05 — reverse scanning and runs](../concepts/05_reverse_scanning_and_runs.ipynb).

- [Q10 — Intersection of Two Arrays II (LC 350)](03_two_sequences.ipynb) — **Easy**. Compare frequency maps against sorted-stream matching. [Problem](https://leetcode.com/problems/intersection-of-two-arrays-ii/).
- [Q13 — Long Pressed Name (LC 925)](04_reverse_scanning.ipynb) — **Easy**. Recognize repeated runs and distinguish them from ordinary subsequences. [Problem](https://leetcode.com/problems/long-pressed-name/).

### Greedy pairing and geometry

Read [concept 06](../concepts/06_sorting_greedy_pairing_and_exchange.ipynb) first. Also read [concept 02 — opposite ends](../concepts/02_opposite_ends_and_sorted_search.ipynb) for the container proof.

- [Q15 — Minimize Maximum Pair Sum in Array (LC 1877)](05_greedy_pairing.ipynb) — **Medium**. Derive extreme pairing through an exchange proof. [Problem](https://leetcode.com/problems/minimize-maximum-pair-sum-in-array/).
- [Q24 — Container With Most Water (LC 11)](08_advanced_counting.ipynb) — **Medium**. Prove why narrowing a container while keeping its shorter side cannot improve its area. [Problem](https://leetcode.com/problems/container-with-most-water/).

### Monotone runs

Read [concept 08](../concepts/08_running_bounds_mountains_and_rainwater.ipynb) first.

- [Q19 — Longest Mountain in Array (LC 845)](07_boundaries_and_water.ipynb) — **Medium**. Scan strict increasing and decreasing runs without restarting work. [Problem](https://leetcode.com/problems/longest-mountain-in-array/).

## Stage C — 4 prerequisite-based applications

### Running extrema and monotonic stack connections

Read [concept 08](../concepts/08_running_bounds_mountains_and_rainwater.ipynb) first. Revisit the stack and prefix/suffix alternatives after those topics; the pointer solutions can be studied now.

- [Q20 — Shortest Unsorted Continuous Subarray (LC 581)](07_boundaries_and_water.ipynb) — **Medium**. Find the outermost inversion endpoints using forward maximum and backward minimum. [Problem](https://leetcode.com/problems/shortest-unsorted-continuous-subarray/).
- [Q21 — Trapping Rain Water (LC 42)](07_boundaries_and_water.ipynb) — **Hard**. Derive per-position water and finalize the smaller known boundary maximum. [Problem](https://leetcode.com/problems/trapping-rain-water/).

### Unique tuples and combinatorial counting

Read [concept 07](../concepts/07_k_sum_duplicates_and_bulk_counting.ipynb) first. Review fixed-element search, combinations and modular arithmetic.

- [Q23 — 4Sum (LC 18)](08_advanced_counting.ipynb) — **Medium**. Extend sorted pair search to two fixed values while skipping duplicate tuples. [Problem](https://leetcode.com/problems/4sum/).
- [Q22 — Number of Subsequences That Satisfy the Given Sum Condition (LC 1498)](08_advanced_counting.ipynb) — **Medium**. Count disjoint groups of index subsets using powers of two and modular arithmetic. [Problem](https://leetcode.com/problems/number-of-subsequences-that-satisfy-the-given-sum-condition/).

## How to practice

1. Read the linked concept and trace its invariant on a small example.
2. Attempt the question independently before opening the solution.
3. Compare the baseline and recommended method, including total sorting cost and extra space.
4. Run the notebook tests, add one edge case of your own, and explain why each pointer movement is safe.
5. Reattempt unfamiliar variations without looking at the solution.

[Revision cheatsheet](../concepts/10_detailed_revision_cheatsheet.ipynb) · [Study standard](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
=======
- Q22 — Number of Subsequences That Satisfy the Given Sum Condition (LC 1498)
- Q23 — 4Sum — unique value tuples (LC 18)
- Q24 — Container With Most Water (LC 11)

[Back to chapter](../README.md)
>>>>>>> d6f0722 (two pinter)
