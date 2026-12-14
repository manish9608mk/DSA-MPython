# Arrays — Practice roadmap and question checklist

**56 interview questions · 16 practice notebooks · 178 Python implementations.** Start with the 27 must-do questions, then do the 8 strengthening questions. Complete the remaining 21 as you learn their prerequisites. The order below is intentional; Q numbers identify problems, not difficulty or the order you must solve them.

[Back to Arrays overview and concept roadmap](../README.md)

## How to practise

Read the relevant concept notebook, attempt the problem without looking at the answer, derive a correct baseline, improve it using the pattern, and explain the invariant and complexity. Run the shared assertions and add your own edge cases. Practise the one-paragraph English interview pitch in your own words. You do not need to memorize all 178 implementations. Tick a question only when you can independently reproduce and explain a valid solution.

## Stage A — 27 must-do questions

### 1. Scanning and basic state

Read concept notebook 01 before this group.

- [ ] [Q01 — Linear search](01_basic_scanning.ipynb) — First matching index; stop correctly.
- [ ] [Q02 — Minimum and maximum](01_basic_scanning.ipynb) — Maintain running minimum and maximum.
- [ ] [Q03 — Second distinct largest](01_basic_scanning.ipynb) — Track two distinct extrema.
- [ ] [Q04 — Check sorted order](01_basic_scanning.ipynb) — Compare adjacent values.

### 2. In-place operations and two pointers

Read concept notebook 02 before this group.

- [ ] [Q05 — Reverse array](02_in_place_compaction_and_merge.ipynb) — Swap endpoints.
- [ ] [Q47 — Remove Element (LC 27)](14_compaction_and_permutation.ipynb) — Read/write pointer and valid prefix.
- [ ] [Q06 — Remove duplicates from sorted array (LC 26)](02_in_place_compaction_and_merge.ipynb) — Keep one copy of each sorted value.
- [ ] [Q48 — Remove Duplicates from Sorted Array II (LC 80)](14_compaction_and_permutation.ipynb) — Generalize compaction to two copies.
- [ ] [Q07 — Move zeroes (LC 283)](02_in_place_compaction_and_merge.ipynb) — Stable compaction; preserve order.
- [ ] [Q08 — Merge sorted array (LC 88)](02_in_place_compaction_and_merge.ipynb) — Merge backwards into spare capacity.
- [ ] [Q49 — Squares of a Sorted Array (LC 977)](14_compaction_and_permutation.ipynb) — Use sorted endpoints and fill output backwards.

### 3. Running state and rearrangement

Read concept notebook 02 before this group.

- [ ] [Q10 — Best time to buy and sell stock (LC 121)](03_carry_running_state_and_rotation.ipynb) — Maintain the best earlier buy price.
- [ ] [Q11 — Majority element (LC 169)](03_carry_running_state_and_rotation.ipynb) — Candidate cancellation and verification.
- [ ] [Q12 — Rotate array (LC 189)](03_carry_running_state_and_rotation.ipynb) — Modulo and three reversals.
- [ ] [Q50 — Next Permutation (LC 31)](14_compaction_and_permutation.ipynb) — Pivot, successor and smallest suffix.

### 4. Subarray and prefix/suffix patterns

Read concept notebook 03 before this group.

- [ ] [Q13 — Maximum subarray (LC 53)](04_kadane_and_subarray_variants.ipynb) — Derive Kadane from ending-at-index state.
- [ ] [Q16 — Product of array except self (LC 238)](05_prefix_suffix_and_range_queries.ipynb) — Left/right products without division.
- [ ] [Q17 — Static range sum queries (LC 303 pattern)](05_prefix_suffix_and_range_queries.ipynb) — Static range sums via prefix differences.
- [ ] [Q51 — Maximum Product Subarray (LC 152)](15_product_and_majority_variants.ipynb) — Track both maximum and minimum products.

### 5. Missing values, duplicates and partition

Read concept notebook 04 before this group.

- [ ] [Q18 — Missing number (LC 268)](06_missing_and_duplicate_values.ipynb) — Use known range, XOR or sum.
- [ ] [Q19 — Find disappeared numbers (LC 448)](06_missing_and_duplicate_values.ipynb) — Mark presence with signs.
- [ ] [Q20 — Find all duplicates (LC 442)](06_missing_and_duplicate_values.ipynb) — Detect a second occurrence.
- [ ] [Q22 — First missing positive (LC 41)](07_index_placement_and_partition.ipynb) — Guarded cyclic placement.
- [ ] [Q24 — Sort colors (LC 75)](07_index_placement_and_partition.ipynb) — Maintain three partition regions (also read concept 02).

### 6. Matrix essentials

Read concept notebook 05 before this group.

- [ ] [Q25 — Rotate image (LC 48)](08_matrix_patterns.ipynb) — Transpose and reverse rows.
- [ ] [Q26 — Spiral matrix (LC 54)](08_matrix_patterns.ipynb) — Shrink four boundaries.
- [ ] [Q27 — Set matrix zeroes (LC 73)](08_matrix_patterns.ipynb) — Discover markers before applying changes.

## Stage B — 8 pattern-strengthening questions

Complete these after Stage A to learn variations of familiar ideas, rather than treating every variation as a new trick.

- [ ] [Q09 — Plus one (LC 66)](03_carry_running_state_and_rotation.ipynb) — Carry from right to left.
- [ ] [Q14 — Maximum sum circular subarray (LC 918)](04_kadane_and_subarray_variants.ipynb) — Circular interval as complement of a minimum interval.
- [ ] [Q15 — Maximum absolute subarray sum (LC 1749)](04_kadane_and_subarray_variants.ipynb) — Maximum and minimum ending sums.
- [ ] [Q21 — Set mismatch (LC 645)](06_missing_and_duplicate_values.ipynb) — Duplicate and missing ID with index placement or equations.
- [ ] [Q23 — Find missing and repeated values (LC 2965)](07_index_placement_and_partition.ipynb) — Grid mismatch using frequencies or sums.
- [ ] [Q53 — Majority Element II (LC 229)](15_product_and_majority_variants.ipynb) — Generalize majority voting to two candidates.
- [ ] [Q54 — Spiral Matrix II (LC 59)](16_duplicate_matrix_and_extrema.ipynb) — Construct a spiral rather than just reading one.
- [ ] [Q56 — Maximum Distance in Arrays (LC 624)](16_duplicate_matrix_and_extrema.ipynb) — Compare running extrema before updating them.

## Stage C — 21 cross-topic questions

Do these after the named prerequisite. Do not get stuck on advanced questions while learning arrays for the first time. Some are natural array applications; others require techniques from later chapters.

### Hashing

- [ ] [Q28 — Two Sum (LC 1)](09_hashing_and_ranking_applications.ipynb) — Complement lookup — highest-priority follow-up after Hashing.
- [ ] [Q29 — Intersection of two arrays (LC 349)](09_hashing_and_ranking_applications.ipynb) — Unique intersection using a set.
- [ ] [Q30 — Distribute candies (LC 575)](09_hashing_and_ranking_applications.ipynb) — Count distinct types and prove the bound.
- [ ] [Q39 — Subarray sum equals k (LC 560)](05_prefix_suffix_and_range_queries.ipynb) — Prefix sum frequencies; revisit after prefix sums too.

### Sorting and Two Pointers

- [ ] [Q31 — Relative ranks (LC 506)](09_hashing_and_ranking_applications.ipynb) — Sort original indices and preserve output positions.
- [ ] [Q32 — Container with most water (LC 11)](10_two_pointers_and_k_sum.ipynb) — Safe endpoint elimination — priority after Two Pointers.
- [ ] [Q33 — 3Sum (LC 15)](10_two_pointers_and_k_sum.ipynb) — Fix one value and solve Two Sum on a sorted suffix.
- [ ] [Q34 — 4Sum (LC 18)](10_two_pointers_and_k_sum.ipynb) — Extend to four values and skip duplicates.

### Binary Search

- [ ] [Q35 — Search insert position (LC 35)](11_binary_search_applications.ipynb) — Find the first valid insertion position.
- [ ] [Q36 — Peak index in mountain array (LC 852)](11_binary_search_applications.ipynb) — Binary search on a mountain slope.
- [ ] [Q37 — Search in rotated sorted array (LC 33)](11_binary_search_applications.ipynb) — Identify the sorted half of a rotated array.
- [ ] [Q38 — Maximum candies allocated to k children (LC 2226)](11_binary_search_applications.ipynb) — Find the largest feasible answer.
- [ ] [Q43 — Search a 2D matrix II (LC 240)](08_matrix_patterns.ipynb) — Use both matrix orderings; compare staircase and row search.
- [ ] [Q55 — Majority Element in a Sorted Array (interview variant)](15_product_and_majority_variants.ipynb) — Verify a middle candidate with two bounds.

### Matrix extensions and construction

- [ ] [Q40 — Pascal's triangle (LC 118)](12_construction_inversions_and_selection.ipynb) — Build Pascal rows using previous rows.
- [ ] [Q42 — Diagonal traverse (LC 498)](08_matrix_patterns.ipynb) — Derive diagonal bounds and alternating direction.

### Linked List, advanced sorting, Heap, Stack and DP

- [ ] [Q52 — Find the Duplicate Number (LC 287)](16_duplicate_matrix_and_extrema.ipynb) — Floyd cycle detection; after Linked List.
- [ ] [Q41 — Count inversions in an array](12_construction_inversions_and_selection.ipynb) — Merge-based inversion counting; after merge sort, Fenwick optional.
- [ ] [Q44 — Kth largest integer represented as a string (LC 1985)](12_construction_inversions_and_selection.ipynb) — Heap and quickselect trade-offs; after Heap and Sorting.
- [ ] [Q45 — Baseball game (LC 682)](13_stack_and_advanced_dp.ipynb) — Simulate score history with a stack.
- [ ] [Q46 — Count permutations with prefix inversion requirements (LC 3193) — optional](13_stack_and_advanced_dp.ipynb) — Optional advanced prefix inversion DP; after DP.

## Mastery check

After Stages A and B, revisit the [revision cheat sheet](../concepts/06_detailed_revision_cheatsheet.ipynb). Pick 10–15 unfamiliar array problems whose prerequisites you already know. Try them without solution hints or pattern labels; explain your approach, code it and test it. Review the concept behind every mistake and retry difficult questions on another day. A fixed question list cannot guarantee every possible interview problem.

[Back to Foundations](../../README.md)
