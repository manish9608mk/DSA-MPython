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
| 08 | [detailed revision cheatsheet](concepts/08_detailed_revision_cheatsheet.ipynb) | Pattern recognition, invariants, costs, common mistakes, decision reference and independent revision exercises. |

Read 00–04 first. Study 06 for collision handling and design after basic patterns. Learn 05 and 07 as cross-topic extensions; return to 08 for revision.

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 22 |
| Strengthening | 7 |
| Advanced / prerequisites | 7 |

## 3. Reuse earlier chapters without unnecessary repetition

- Arrays: [Two Sum and related lookup applications](../02_arrays/questions/09_hashing_and_ranking_applications.ipynb), [prefix-sum applications](../02_arrays/questions/05_prefix_suffix_and_range_queries.ipynb).
- Strings: [frequency and signatures](../03_strings/questions/03_frequency_and_signatures.ipynb), [sliding window basics](../03_strings/questions/05_sliding_window_foundations.ipynb), [advanced windows](../03_strings/questions/06_advanced_substring_windows.ipynb), [pattern matching](../03_strings/questions/07_pattern_matching.ipynb).
- Repeated problems in this chapter reinforce a different invariant (e.g. frequency vs earliest prefix). If already mastered, review the specific trade-off and move on.

## 4. Revision notes

Use concept 08 for final revision. XOR examples are supplemental; advanced rolling hash and ordered windows can wait for their prerequisites. The existing 36-question roadmap remains unchanged.

[Study standard](../../00_guide/dsa_study_format.md) · [Foundations](../README.md)

Next: Recursion.
