# Hashing in Python — DSA learning roadmap

## 1. Study concepts in order

| Order | Notebook | What to learn |
|---|---|---|
| 00 | [hashing and python basics](concepts/00_hashing_and_python_basics.ipynb) | Hashing, hashability, Python dict/set, operations, direct addressing, references, copies, collisions, cost model and beginner drills. |
| 01 | [dictionary set and frequency](concepts/01_dictionary_set_and_frequency.ipynb) | Frequency maps, membership, duplicate detection, Counter, defaultdict, dictionary methods, first/last/all positions, multiset and ranking. |
| 02 | [lookup complements and pair counting](concepts/02_lookup_complements_and_pair_counting.ipynb) | Complement equations, count index pairs vs unique value pairs, XOR lookup, 4Sum II and consecutive sequences. |
| 03 | [grouping signatures and bijections](concepts/03_grouping_signatures_and_bijections.ipynb) | Canonical keys, two-way mapping, frequency invariants, composite keys and proof of signature correctness. |
| 04 | [prefix sum and hash map](concepts/04_prefix_sum_and_hash_map.ipynb) | Prefix counts, earliest/latest boundaries, shortest/longest exact sums, balanced states, remainder equivalence and prefix XOR. |
| 05 | [sliding window with hashing](concepts/05_sliding_window_with_hashing.ipynb) | Fixed windows, distinct counts, last-seen indices, longest and exactly-k windows with proof of at-most subtraction. |
| 06 | [hash table internals and custom keys](concepts/06_hash_table_internals_and_custom_keys.ipynb) | Chaining, open addressing, tombstones, load factor, resizing, probing variants, custom equality and design. |
| 07 | [rolling hash and ordered lookup](concepts/07_rolling_hash_and_ordered_lookup.ipynb) | Polynomial fingerprints, verified streaming matches, deliberate collision example, prefix hashes, ordered lookup and integer buckets. |
| 08 | [detailed revision cheatsheet](concepts/08_detailed_revision_cheatsheet.ipynb) | Pattern recognition, invariants, costs, common mistakes, decision checklist and independent revision exercises. |

Read 00–04 first. Study 06 for collision handling and design after basic patterns. Learn 05 and 07 as cross-topic extensions; return to 08 for revision.

## 2. Must-do — 22 questions

| Pattern | Questions |
|---|---|
| Membership and frequency | [Q01 — Contains Duplicate (LC 217)](questions/01_membership_and_duplicates.ipynb); [Q02 — Contains Duplicate II (LC 219)](questions/01_membership_and_duplicates.ipynb); [Q03 — Intersection of Two Arrays II (LC 350)](questions/01_membership_and_duplicates.ipynb); [Q04 — Unique Number of Occurrences (LC 1207)](questions/01_membership_and_duplicates.ipynb); [Q05 — Ransom Note (LC 383)](questions/02_frequency_counting.ipynb); [Q08 — Sort Characters by Frequency (LC 451)](questions/02_frequency_counting.ipynb) |
| Complements and multiplicity | [Q09 — Two Sum (LC 1) — complement revision](questions/03_complement_and_pair_counting.ipynb); [Q10 — Count Pairs with Target Sum (interview variant)](questions/03_complement_and_pair_counting.ipynb); [Q11 — Number of Good Pairs (LC 1512)](questions/03_complement_and_pair_counting.ipynb); [Q12 — 4Sum II (LC 454)](questions/03_complement_and_pair_counting.ipynb) |
| Signatures and mappings | [Q13 — Group Anagrams (LC 49) — hashing revision](questions/04_grouping_and_bijections.ipynb); [Q15 — Word Pattern (LC 290)](questions/04_grouping_and_bijections.ipynb); [Q16 — Determine if Two Strings Are Close (LC 1657)](questions/04_grouping_and_bijections.ipynb) |
| Runs and composite keys | [Q17 — Longest Consecutive Sequence (LC 128)](questions/05_runs_and_composite_keys.ipynb); [Q18 — Longest Harmonious Subsequence (LC 594)](questions/05_runs_and_composite_keys.ipynb); [Q19 — Brick Wall (LC 554)](questions/05_runs_and_composite_keys.ipynb); [Q20 — Valid Sudoku (LC 36)](questions/05_runs_and_composite_keys.ipynb) |
| Prefix maps | [Q21 — Subarray Sum Equals K (LC 560) — prefix-map revision](questions/06_prefix_sum_fundamentals.ipynb); [Q22 — Longest Subarray with Sum K (interview variant)](questions/06_prefix_sum_fundamentals.ipynb); [Q23 — Contiguous Array (LC 525)](questions/06_prefix_sum_fundamentals.ipynb); [Q24 — Subarray Sums Divisible by K (LC 974)](questions/06_prefix_sum_fundamentals.ipynb); [Q25 — Continuous Subarray Sum (LC 523)](questions/07_prefix_transformations_and_windows.ipynb) |

## 3. Strengthening — 7 questions

- [Q06 — Valid Anagram (LC 242) — hashing revision](questions/02_frequency_counting.ipynb) — Compare multisets rather than order.
- [Q07 — First Unique Character (LC 387) — hashing revision](questions/02_frequency_counting.ipynb) — Count then scan original order.
- [Q14 — Isomorphic Strings (LC 205) — hashing revision](questions/04_grouping_and_bijections.ipynb) — Check forward and reverse mappings.
- [Q29 — Top K Frequent Elements (LC 347)](questions/08_frequency_ranking_and_design.ipynb) — Count, sort, heap, bucket trade-offs.
- [Q36 — Equal Row and Column Pairs (LC 2352)](questions/09_hash_tables_and_advanced_keys.ipynb) — Hash ordered row/column tuples.
- [Q32 — Design HashSet (LC 705)](questions/08_frequency_ranking_and_design.ipynb) — Implement set collisions and resize.
- [Q33 — Design HashMap (LC 706)](questions/09_hash_tables_and_advanced_keys.ipynb) — Implement map updates and collisions.

## 4. Advanced / prerequisites — 7 questions

| Prerequisite | Questions |
|---|---|
| Sliding Window | [Q26 — Count Number of Nice Subarrays (LC 1248)](questions/07_prefix_transformations_and_windows.ipynb); [Q27 — Fruit Into Baskets (LC 904)](questions/07_prefix_transformations_and_windows.ipynb); [Q28 — Subarrays with K Different Integers (LC 992)](questions/07_prefix_transformations_and_windows.ipynb) |
| Heap / priority queue | [Q30 — Top K Frequent Words (LC 692)](questions/08_frequency_ranking_and_design.ipynb) |
| List + map design | [Q31 — Insert Delete GetRandom O(1) (LC 380)](questions/08_frequency_ranking_and_design.ipynb) |
| Ordered windows / buckets | [Q34 — Contains Duplicate III (LC 220)](questions/09_hash_tables_and_advanced_keys.ipynb) |
| Binary search + rolling hash | [Q35 — Longest Duplicate Substring (LC 1044)](questions/09_hash_tables_and_advanced_keys.ipynb) |

## 5. Reuse earlier chapters without unnecessary repetition

- Arrays: [Two Sum and related lookup applications](../02_arrays/questions/09_hashing_and_ranking_applications.ipynb), [prefix-sum applications](../02_arrays/questions/05_prefix_suffix_and_range_queries.ipynb).
- Strings: [frequency and signatures](../03_strings/questions/03_frequency_and_signatures.ipynb), [sliding window basics](../03_strings/questions/05_sliding_window_foundations.ipynb), [advanced windows](../03_strings/questions/06_advanced_substring_windows.ipynb), [pattern matching](../03_strings/questions/07_pattern_matching.ipynb).
- Repeated problems in this chapter reinforce a different invariant (e.g. frequency vs earliest prefix). If already mastered, review the specific trade-off and move on.

## 6. How to know that you understand hashing

- Can you choose among a set, dictionary, Counter and direct-address array, and explain their costs?
- Can you derive the required key from a pair equation or prefix relation instead of memorizing solutions?
- Can you explain when to keep frequencies, first/last indices, all positions or a canonical signature?
- Can you trace a prefix map, a sliding window and a collision-resolution example by hand?
- Can you explain expected versus worst-case complexity, key construction costs and resizing?
- Can you solve 10–15 unseen variations independently after the 22 must-do and 7 strengthening questions?

Use concept 08 for final revision. XOR examples are supplemental; advanced rolling hash and ordered windows can wait for their prerequisites. The existing 36-question roadmap remains unchanged.

**[Full practice checklist](questions/README.md)** · [Study standard](../../00_guide/dsa_study_format.md) · [Foundations](../README.md)

Next: Recursion.
