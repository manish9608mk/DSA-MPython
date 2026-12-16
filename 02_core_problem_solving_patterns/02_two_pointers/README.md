# Two Pointers in Python — DSA learning roadmap

**11 concept notebooks · 8 practice notebooks · 24 selected question entries.**

Learn two pointers from the first index operation to advanced counting, greedy proofs and boundary scans. The chapter uses simple English, concrete analogies, diagrams, dry runs, correctness invariants, runnable Python and shared tests. Study the reasoning rather than memorizing code. Prerequisites: Arrays, Strings, Hashing, Recursion and Sorting.

## 1. Concept study order

| Order | Notebook | What to learn |
|---|---|---|
| 00 | [Python basics and first solution](concepts/00_two_pointers_and_python_basics.ipynb) | Index meaning, list mutation, string immutability, first reversal and sorted pair |
| 01 | [Invariants and pattern recognition](concepts/01_invariants_and_pattern_recognition.ipynb) | Four traversal shapes, discard proof, aggregate complexity, counterexamples |
| 02 | [Opposite ends and sorted search](concepts/02_opposite_ends_and_sorted_search.ipynb) | Pair sum, palindrome, sorted squares, container proof |
| 03 | [Reader/writer and in-place updates](concepts/03_reader_writer_and_in_place_updates.ipynb) | Stable filtering, duplicate caps, move zeroes, unordered deletion |
| 04 | [Two sequences merge and matching](concepts/04_two_sequences_merge_and_matching.ipynb) | Sorted merge, backward merge, intersection, subsequence, interval endpoints |
| 05 | [Reverse scanning and runs](concepts/05_reverse_scanning_and_runs.ipynb) | Backspace survivor scan, long-press matching, token boundaries |
| 06 | [Greedy pairing and exchange](concepts/06_sorting_greedy_pairing_and_exchange.ipynb) | Boats, minimax pairing, exact disjoint pairs |
| 07 | [K-sum and bulk counting](concepts/07_k_sum_duplicates_and_bulk_counting.ipynb) | 3Sum, 4Sum idea, closest sum, triangles, pair/subsequence counts |
| 08 | [Running bounds and rainwater](concepts/08_running_bounds_mountains_and_rainwater.ipynb) | Mountain runs, inversion endpoints, water formula and two pointers |
| 09 | [Fast/slow and pattern boundaries](concepts/09_fast_slow_and_pattern_boundaries.ipynb) | Cycle preview, entry proof, when to use sliding window or hashing |
| 10 | [Detailed revision cheatsheet](concepts/10_detailed_revision_cheatsheet.ipynb) | Templates, complexity, mistakes, self-test and differential checks |

Start with 00–01 before attempting any practice. Study 02–05 for core pointer movements. Then 06–08 for advanced applications. Notebook 09 previews linked-list cycle reasoning; revisit it after linked lists. Use 10 for revision.

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 15 |
| Strengthening | 5 |
| Advanced / prerequisites | 4 |

The recommended pointer solutions for Q20–Q23 can be studied now; other approaches connect to later chapters.

## 3. Connect to Foundations

- [Arrays](../../01_foundations/02_arrays/) — revisit 3Sum, 4Sum, Move Zeroes, Merge Sorted Array and other array transformations where available. Use the proof from this chapter rather than memorizing duplicate code.
- [Strings](../../01_foundations/03_strings/) — palindrome and subsequence, character contracts and immutability.
- [Hashing](../../01_foundations/04_hashing/) — unsorted exact pairs and frequency maps.
- [Recursion](../../01_foundations/05_recursion/) — recursive enumeration baselines and general k-sum thinking.
- [Sorting](../01_sorting/) — sorting cost, preserving indices, intervals and greedy reasoning.

## 4. Revision notes

[Back to Phase 02](../README.md)

Next: [Sliding Window](../03_sliding_window/).
