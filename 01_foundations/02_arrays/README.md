# Arrays in Python — DSA learning roadmap

Learn arrays from the basic Python list syntax to interview-ready problem-solving. This chapter contains **7 concept notebooks, 16 practice notebooks, 56 interview questions and 178 Python implementations**, plus beginner drills in Notebook 00.

## What should I solve first?

**Start with the 27 must-do questions below.** They cover the main array patterns. Then solve the 8 strengthening questions to complete the standalone foundation (35 questions total). Save the remaining 21 for later chapters so you do not have to learn every advanced technique at once.

## 1. Concept study order

| Order | Notebook | What to learn |
|---|---|---|
| 00 | [array and python list basics](concepts/00_array_and_python_list_basics.ipynb) | Start here: traditional arrays vs Python lists, syntax, indexing, copying, methods and basic drills. |
| 01 | [array foundations and python lists](concepts/01_array_foundations_and_python_lists.ipynb) | Memory, operation costs, amortized append and scan invariants. |
| 02 | [scanning two pointers and in place](concepts/02_scanning_two_pointers_and_in_place.ipynb) | Running state, compaction, backward merge, rotation and partition. |
| 03 | [subarrays prefix suffix and kadane](concepts/03_subarrays_prefix_suffix_and_kadane.ipynb) | Contiguous subarrays, prefix/suffix products and Kadane variants. |
| 04 | [index as hash and cyclic placement](concepts/04_index_as_hash_and_cyclic_placement.ipynb) | Sign marking, bounded IDs, XOR and cyclic placement. |
| 05 | [matrices and 2d arrays](concepts/05_matrices_and_2d_arrays.ipynb) | Matrix boundaries, rotation, traversal and sorted search. |
| 06 | [detailed revision cheatsheet](concepts/06_detailed_revision_cheatsheet.ipynb) | Revision: formulas, invariants, complexity traps and edge cases. |

Study 00 and 01 first. Then read 02–05 in order, completing the matching practice groups as you go. Use 06 for revision after practice. Notebook 00 uses only the standard library; NumPy is optional context, not an interview requirement.

## 2. Must-do questions — 27

| Group | Questions in recommended order | Skill |
|---|---|---|
| Scanning and basic state | [Q01 — Linear search](questions/01_basic_scanning.ipynb); [Q02 — Minimum and maximum](questions/01_basic_scanning.ipynb); [Q03 — Second distinct largest](questions/01_basic_scanning.ipynb); [Q04 — Check sorted order](questions/01_basic_scanning.ipynb) | First matching index; stop correctly. Maintain running minimum and maximum. Track two distinct extrema. Compare adjacent values. |
| In-place operations and two pointers | [Q05 — Reverse array](questions/02_in_place_compaction_and_merge.ipynb); [Q47 — Remove Element](questions/14_compaction_and_permutation.ipynb); [Q06 — Remove duplicates from sorted array](questions/02_in_place_compaction_and_merge.ipynb); [Q48 — Remove Duplicates from Sorted Array II](questions/14_compaction_and_permutation.ipynb); [Q07 — Move zeroes](questions/02_in_place_compaction_and_merge.ipynb); [Q08 — Merge sorted array](questions/02_in_place_compaction_and_merge.ipynb); [Q49 — Squares of a Sorted Array](questions/14_compaction_and_permutation.ipynb) | Swap endpoints. Read/write pointer and valid prefix. Keep one copy of each sorted value. Generalize compaction to two copies. Stable compaction; preserve order. Merge backwards into spare capacity. Use sorted endpoints and fill output backwards. |
| Running state and rearrangement | [Q10 — Best time to buy and sell stock](questions/03_carry_running_state_and_rotation.ipynb); [Q11 — Majority element](questions/03_carry_running_state_and_rotation.ipynb); [Q12 — Rotate array](questions/03_carry_running_state_and_rotation.ipynb); [Q50 — Next Permutation](questions/14_compaction_and_permutation.ipynb) | Maintain the best earlier buy price. Candidate cancellation and verification. Modulo and three reversals. Pivot, successor and smallest suffix. |
| Subarray and prefix/suffix patterns | [Q13 — Maximum subarray](questions/04_kadane_and_subarray_variants.ipynb); [Q16 — Product of array except self](questions/05_prefix_suffix_and_range_queries.ipynb); [Q17 — Static range sum queries](questions/05_prefix_suffix_and_range_queries.ipynb); [Q51 — Maximum Product Subarray](questions/15_product_and_majority_variants.ipynb) | Derive Kadane from ending-at-index state. Left/right products without division. Static range sums via prefix differences. Track both maximum and minimum products. |
| Missing values, duplicates and partition | [Q18 — Missing number](questions/06_missing_and_duplicate_values.ipynb); [Q19 — Find disappeared numbers](questions/06_missing_and_duplicate_values.ipynb); [Q20 — Find all duplicates](questions/06_missing_and_duplicate_values.ipynb); [Q22 — First missing positive](questions/07_index_placement_and_partition.ipynb); [Q24 — Sort colors](questions/07_index_placement_and_partition.ipynb) | Use known range, XOR or sum. Mark presence with signs. Detect a second occurrence. Guarded cyclic placement. Maintain three partition regions (also read concept 02). |
| Matrix essentials | [Q25 — Rotate image](questions/08_matrix_patterns.ipynb); [Q26 — Spiral matrix](questions/08_matrix_patterns.ipynb); [Q27 — Set matrix zeroes](questions/08_matrix_patterns.ipynb) | Transpose and reverse rows. Shrink four boundaries. Discover markers before applying changes. |

## 3. Strengthen your foundation — 8 more

- [Q09 — Plus one (LC 66)](questions/03_carry_running_state_and_rotation.ipynb) — Carry from right to left.
- [Q14 — Maximum sum circular subarray (LC 918)](questions/04_kadane_and_subarray_variants.ipynb) — Circular interval as complement of a minimum interval.
- [Q15 — Maximum absolute subarray sum (LC 1749)](questions/04_kadane_and_subarray_variants.ipynb) — Maximum and minimum ending sums.
- [Q21 — Set mismatch (LC 645)](questions/06_missing_and_duplicate_values.ipynb) — Duplicate and missing ID with index placement or equations.
- [Q23 — Find missing and repeated values (LC 2965)](questions/07_index_placement_and_partition.ipynb) — Grid mismatch using frequencies or sums.
- [Q53 — Majority Element II (LC 229)](questions/15_product_and_majority_variants.ipynb) — Generalize majority voting to two candidates.
- [Q54 — Spiral Matrix II (LC 59)](questions/16_duplicate_matrix_and_extrema.ipynb) — Construct a spiral rather than just reading one.
- [Q56 — Maximum Distance in Arrays (LC 624)](questions/16_duplicate_matrix_and_extrema.ipynb) — Compare running extrema before updating them.

## 4. Later interview applications — 21

| Prerequisite | Questions to revisit |
|---|---|
| Hashing | [Q28 — Two Sum (LC 1)](questions/09_hashing_and_ranking_applications.ipynb); [Q29 — Intersection of two arrays (LC 349)](questions/09_hashing_and_ranking_applications.ipynb); [Q30 — Distribute candies (LC 575)](questions/09_hashing_and_ranking_applications.ipynb); [Q39 — Subarray sum equals k (LC 560)](questions/05_prefix_suffix_and_range_queries.ipynb) |
| Sorting and Two Pointers | [Q31 — Relative ranks (LC 506)](questions/09_hashing_and_ranking_applications.ipynb); [Q32 — Container with most water (LC 11)](questions/10_two_pointers_and_k_sum.ipynb); [Q33 — 3Sum (LC 15)](questions/10_two_pointers_and_k_sum.ipynb); [Q34 — 4Sum (LC 18)](questions/10_two_pointers_and_k_sum.ipynb) |
| Binary Search | [Q35 — Search insert position (LC 35)](questions/11_binary_search_applications.ipynb); [Q36 — Peak index in mountain array (LC 852)](questions/11_binary_search_applications.ipynb); [Q37 — Search in rotated sorted array (LC 33)](questions/11_binary_search_applications.ipynb); [Q38 — Maximum candies allocated to k children (LC 2226)](questions/11_binary_search_applications.ipynb); [Q43 — Search a 2D matrix II (LC 240)](questions/08_matrix_patterns.ipynb); [Q55 — Majority Element in a Sorted Array (interview variant)](questions/15_product_and_majority_variants.ipynb) |
| Matrix extensions and construction | [Q40 — Pascal's triangle (LC 118)](questions/12_construction_inversions_and_selection.ipynb); [Q42 — Diagonal traverse (LC 498)](questions/08_matrix_patterns.ipynb) |
| Linked List, advanced sorting, Heap, Stack and DP | [Q52 — Find the Duplicate Number (LC 287)](questions/16_duplicate_matrix_and_extrema.ipynb); [Q41 — Count inversions in an array](questions/12_construction_inversions_and_selection.ipynb); [Q44 — Kth largest integer represented as a string (LC 1985)](questions/12_construction_inversions_and_selection.ipynb); [Q45 — Baseball game (LC 682)](questions/13_stack_and_advanced_dp.ipynb); [Q46 — Count permutations with prefix inversion requirements (LC 3193) — optional](questions/13_stack_and_advanced_dp.ipynb) |

Do not skip these forever: revisit them as each prerequisite is completed. In particular, Two Sum, Container With Most Water, 3Sum, rotated-array search and Subarray Sum Equals K are valuable cross-topic interview exercises. Q46 is optional advanced DP.

## 5. How to know that you understand arrays

- Can you explain traditional arrays versus Python lists, common operation costs, slicing, references and mutation?
- Can you independently implement scanning, compaction, backward merge, reversal/rotation, Kadane, prefix products, cyclic placement and matrix boundaries?
- Can you explain why the algorithm works, estimate time and auxiliary space, handle edge cases, and speak about it in simple English?
- Can you solve 10–15 unseen problems involving the patterns you have learned without reading the solution first?

If you are stuck, revise the relevant concept, redo the question without notes, and try a fresh variation. Completing a fixed number of problems does not guarantee that you can solve every array problem. Mastery means transferring the idea to unfamiliar inputs and problem statements.

**[Open the full question-by-question practice checklist](questions/README.md)** · [Back to Foundations](../README.md)

Next: Strings, Hashing and Recursion, followed by the dedicated core problem-solving patterns.
