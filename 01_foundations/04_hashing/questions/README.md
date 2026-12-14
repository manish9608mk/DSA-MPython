# Hashing — practice roadmap and question checklist

**36 questions · 9 focused notebooks · 113 Python solution implementations.** Each question follows the established Arrays/Strings five-section format.

[Concept roadmap](../README.md) · [Repository study standard](../../../00_guide/dsa_study_format.md)

## Stage A — 22 must-do questions

### Membership and frequency

- [ ] [Q01 — Contains Duplicate (LC 217)](01_membership_and_duplicates.ipynb) — Detect repeated values with seen-state.
- [ ] [Q02 — Contains Duplicate II (LC 219)](01_membership_and_duplicates.ipynb) — Bound the set to the previous k indices.
- [ ] [Q03 — Intersection of Two Arrays II (LC 350)](01_membership_and_duplicates.ipynb) — Consume one count per matching occurrence.
- [ ] [Q04 — Unique Number of Occurrences (LC 1207)](01_membership_and_duplicates.ipynb) — Check uniqueness of frequency values.
- [ ] [Q05 — Ransom Note (LC 383)](02_frequency_counting.ipynb) — Consume available characters without reuse.
- [ ] [Q08 — Sort Characters by Frequency (LC 451)](02_frequency_counting.ipynb) — Rank frequency groups; ties arbitrary.

### Complements and multiplicity

- [ ] [Q09 — Two Sum (LC 1) — complement revision](03_complement_and_pair_counting.ipynb) — Query complement before insertion.
- [ ] [Q10 — Count Pairs with Target Sum (interview variant)](03_complement_and_pair_counting.ipynb) — Count earlier complementary occurrences.
- [ ] [Q11 — Number of Good Pairs (LC 1512)](03_complement_and_pair_counting.ipynb) — Convert frequency c to c(c-1)/2 pairs.
- [ ] [Q12 — 4Sum II (LC 454)](03_complement_and_pair_counting.ipynb) — Count pair sums across independent arrays.

### Signatures and mappings

- [ ] [Q13 — Group Anagrams (LC 49) — hashing revision](04_grouping_and_bijections.ipynb) — Use an immutable canonical signature.
- [ ] [Q15 — Word Pattern (LC 290)](04_grouping_and_bijections.ipynb) — Map pattern characters to distinct words.
- [ ] [Q16 — Determine if Two Strings Are Close (LC 1657)](04_grouping_and_bijections.ipynb) — Compare character set and frequency multiset.

### Runs and composite keys

- [ ] [Q17 — Longest Consecutive Sequence (LC 128)](05_runs_and_composite_keys.ipynb) — Expand only from run starts.
- [ ] [Q18 — Longest Harmonious Subsequence (LC 594)](05_runs_and_composite_keys.ipynb) — Join frequencies of neighboring values.
- [ ] [Q19 — Brick Wall (LC 554)](05_runs_and_composite_keys.ipynb) — Count internal cumulative edge positions.
- [ ] [Q20 — Valid Sudoku (LC 36)](05_runs_and_composite_keys.ipynb) — Represent row, column and box constraints.

### Prefix maps

- [ ] [Q21 — Subarray Sum Equals K (LC 560) — prefix-map revision](06_prefix_sum_fundamentals.ipynb) — Count earlier prefix sums p-k.
- [ ] [Q22 — Longest Subarray with Sum K (interview variant)](06_prefix_sum_fundamentals.ipynb) — Preserve earliest prefix boundary.
- [ ] [Q23 — Contiguous Array (LC 525)](06_prefix_sum_fundamentals.ipynb) — Transform 0 to -1 for equal balance.
- [ ] [Q24 — Subarray Sums Divisible by K (LC 974)](06_prefix_sum_fundamentals.ipynb) — Count equal prefix remainders.
- [ ] [Q25 — Continuous Subarray Sum (LC 523)](07_prefix_transformations_and_windows.ipynb) — Use earliest remainder and minimum distance.

## Stage B — 7 strengthening / revision questions

Some questions deliberately revisit earlier chapters from a hashing perspective. If you can independently solve and explain those already, check them off rather than memorizing the same code again.

### String revision

- [ ] [Q06 — Valid Anagram (LC 242) — hashing revision](02_frequency_counting.ipynb) — Compare multisets rather than order.
- [ ] [Q07 — First Unique Character (LC 387) — hashing revision](02_frequency_counting.ipynb) — Count then scan original order.
- [ ] [Q14 — Isomorphic Strings (LC 205) — hashing revision](04_grouping_and_bijections.ipynb) — Check forward and reverse mappings.

### Frequency and composite keys

- [ ] [Q29 — Top K Frequent Elements (LC 347)](08_frequency_ranking_and_design.ipynb) — Count, sort, heap, bucket trade-offs.
- [ ] [Q36 — Equal Row and Column Pairs (LC 2352)](09_hash_tables_and_advanced_keys.ipynb) — Hash ordered row/column tuples.

### Hash table design

- [ ] [Q32 — Design HashSet (LC 705)](08_frequency_ranking_and_design.ipynb) — Implement set collisions and resize.
- [ ] [Q33 — Design HashMap (LC 706)](09_hash_tables_and_advanced_keys.ipynb) — Implement map updates and collisions.

## Stage C — 7 cross-topic questions

Learn or revisit the named prerequisite before attempting these.

### Sliding Window

- [ ] [Q26 — Count Number of Nice Subarrays (LC 1248)](07_prefix_transformations_and_windows.ipynb) — Transform parity; compare prefix and window.
- [ ] [Q27 — Fruit Into Baskets (LC 904)](07_prefix_transformations_and_windows.ipynb) — Maintain at most two active keys.
- [ ] [Q28 — Subarrays with K Different Integers (LC 992)](07_prefix_transformations_and_windows.ipynb) — Subtract counts of at-most windows.

### Heap / priority queue

- [ ] [Q30 — Top K Frequent Words (LC 692)](08_frequency_ranking_and_design.ipynb) — Respect lexicographic ties.

### List + map design

- [ ] [Q31 — Insert Delete GetRandom O(1) (LC 380)](08_frequency_ranking_and_design.ipynb) — Swap-delete and keep index map consistent.

### Ordered windows / buckets

- [ ] [Q34 — Contains Duplicate III (LC 220)](09_hash_tables_and_advanced_keys.ipynb) — Use integer buckets plus an index window.

### Binary search + rolling hash

- [ ] [Q35 — Longest Duplicate Substring (LC 1044)](09_hash_tables_and_advanced_keys.ipynb) — Verify rolling-hash candidates.

## Completion rule

Try each question before reading its code. Explain what the map/set stores, when it updates, why the invariant is sufficient, and expected time and auxiliary space. Then run all approaches, including assertions, on small inputs. Slow baselines are not intended for full-size online judge constraints. For design questions, test repeated insertions, missing deletions, collisions and last-element cases.

[Revision cheat sheet](../concepts/08_detailed_revision_cheatsheet.ipynb) · [Concept roadmap](../README.md)
