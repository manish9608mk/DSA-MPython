# Arrays — Practice roadmap

46 questions, 13 focused notebooks, 142 executable Python implementations. Each question retains its original number and five-section interview coaching format, including all meaningful approaches, complexity, dry run, shared tests and speaking script. Open one notebook at a time. The questions are grouped by pattern rather than strictly by number.

| Notebook | Questions | Focus |
|---|---|---|
| [Basic scanning and order checks](01_basic_scanning.ipynb) | Q01, Q02, Q03, Q04 | Core: direct traversal, running extrema and adjacent comparisons. |
| [In-place compaction, reversal and merge](02_in_place_compaction_and_merge.ipynb) | Q05, Q06, Q07, Q08 | Core: read/write pointers, stable compaction and backwards merge. |
| [Carry, running state and rotation](03_carry_running_state_and_rotation.ipynb) | Q09, Q10, Q11, Q12 | Core: backward carry, minimum-so-far, cancellation and cyclic blocks. |
| [Kadane and subarray variants](04_kadane_and_subarray_variants.ipynb) | Q13, Q14, Q15 | Core: derive maximum/minimum ending state from contiguous intervals. |
| [Prefix, suffix and range queries](05_prefix_suffix_and_range_queries.ipynb) | Q16, Q17, Q39 | Q16–17 are core. Revisit Q39 after Hashing and Prefix Sum. |
| [Missing and duplicate values](06_missing_and_duplicate_values.ipynb) | Q18, Q19, Q20, Q21 | Core: value-range assumptions, marking, frequency tables, XOR and arithmetic. |
| [Index placement and partition](07_index_placement_and_partition.ipynb) | Q22, Q23, Q24 | Core: home indices, bounded value ranges and region invariants. |
| [Matrix patterns](08_matrix_patterns.ipynb) | Q25, Q26, Q27, Q42, Q43 | Q25–27 are core. Q42–43 extend matrix traversal and ordered elimination. |
| [Hashing and ranking applications](09_hashing_and_ranking_applications.ipynb) | Q28, Q29, Q30, Q31 | Revisit after Hashing and Sorting. Preserve original indices and order contracts. |
| [Two pointers and k-sum](10_two_pointers_and_k_sum.ipynb) | Q32, Q33, Q34 | Revisit after Sorting and Two Pointers. Learn safe elimination and duplicate handling. |
| [Binary search applications](11_binary_search_applications.ipynb) | Q35, Q36, Q37, Q38 | Revisit after Binary Search. Distinguish searching positions from searching feasible answers. |
| [Construction, inversions and selection](12_construction_inversions_and_selection.ipynb) | Q40, Q41, Q44 | Pascal construction, merge/Fenwick inversion counting, and heap/quickselect trade-offs. |
| [Stack and advanced DP applications](13_stack_and_advanced_dp.ipynb) | Q45, Q46 | Optional cross-topic problems. Revisit after Stack and Dynamic Programming. |

## Learning order

Complete core Q01–Q27 first (in notebooks 01–08, skipping advanced questions until prerequisites are covered). Then revisit mixed Q28–Q46 as the relevant later topics are learned. Do not memorize the implementations: identify the invariant, derive the optimization, run the shared assertions, and solve a fresh variation without hints. A fixed question collection cannot guarantee coverage of every possible interview problem.

[Return to Foundations](../../README.md)
