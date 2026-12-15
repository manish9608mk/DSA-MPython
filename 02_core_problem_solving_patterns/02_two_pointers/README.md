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

## 2. Must-do questions — 15

| Group | Questions | Skill |
|---|---|---|
| Opposite ends (02) | [Q01 Reverse a list; Q02 Two Sum II; Q03 Squares of a Sorted Array; Q04 Reverse Vowels](questions/01_opposite_ends.ipynb) | Safe endpoint movement, symmetry and output direction. |
| Reader/writer (03) | [Q05 Remove Element; Q06 Remove Duplicates II; Q07 Move Zeroes](questions/02_reader_writer.ipynb) | Stable valid prefix, run counting and mutation. |
| Two sequences (04) | [Q08 Merge Strings Alternately; Q09 Is Subsequence; Q11 Interval List Intersections](questions/03_two_sequences.ipynb) | Independent cursors and exhausted endpoint proof. |
| Reverse scans (05) | [Q12 Backspace String Compare](questions/04_reverse_scanning.ipynb) | Reverse survivor traversal. |
| Greedy (06) | [Q14 Boats to Save People](questions/05_greedy_pairing.ipynb) | Exchange argument. |
| Fixed element / counts (07) | [Q16 3Sum Closest; Q17 Valid Triangle Number; Q18 Count Pairs Below Target](questions/06_k_sum_and_counting.ipynb) | Monotone distance and bulk counting. |

## 3. Strengthening questions — 5

| Question | Why |
|---|---|
| [Q10 Intersection of Two Arrays II](questions/03_two_sequences.ipynb) | Compare hashing vs sorted stream. |
| [Q13 Long Pressed Name](questions/04_reverse_scanning.ipynb) | Match repeated runs. |
| [Q15 Minimize Maximum Pair Sum](questions/05_greedy_pairing.ipynb) | Prove extreme pairing. |
| [Q19 Longest Mountain](questions/07_boundaries_and_water.ipynb) | Scan slopes and avoid repeated work. |
| [Q24 Container With Most Water](questions/08_advanced_counting.ipynb) | Prove shorter-boundary elimination. |

## 4. Later applications — 4

| Question | Prerequisite / skill |
|---|---|
| [Q20 Shortest Unsorted Continuous Subarray](questions/07_boundaries_and_water.ipynb) | Running extrema; revisit monotonic stack alternative later. |
| [Q21 Trapping Rain Water](questions/07_boundaries_and_water.ipynb) | Maxima formula; revisit prefix/suffix and stack alternatives later. |
| [Q22 Number of Subsequences That Satisfy the Given Sum Condition](questions/08_advanced_counting.ipynb) | Counting subsets, modular powers. |
| [Q23 4Sum](questions/08_advanced_counting.ipynb) | Unique tuples and nested fixed elements. |

The recommended pointer solutions for Q20–Q23 can be studied now; other approaches connect to later chapters.

## 5. Connect to Foundations

- [Arrays](../../01_foundations/02_arrays/) — revisit 3Sum, 4Sum, Move Zeroes, Merge Sorted Array and other array transformations where available. Use the proof from this chapter rather than memorizing duplicate code.
- [Strings](../../01_foundations/03_strings/) — palindrome and subsequence, character contracts and immutability.
- [Hashing](../../01_foundations/04_hashing/) — unsorted exact pairs and frequency maps.
- [Recursion](../../01_foundations/05_recursion/) — recursive enumeration baselines and general k-sum thinking.
- [Sorting](../01_sorting/) — sorting cost, preserving indices, intervals and greedy reasoning.

## 6. How to know that you understand two pointers

- Can you state an invariant, prove the movement, and explain termination?
- Can you distinguish opposite ends, reader/writer, independent streams, and fast/slow?
- Can you justify when sorted order is necessary and when sorting is wrong?
- Can you distinguish output space, auxiliary space, and preprocessing cost?
- Can you handle duplicates, strict comparisons, empty inputs, and mutation?
- Can you solve unfamiliar variants without remembering exact code?

All practice notebooks use the [agreed study format](../../00_guide/dsa_study_format.md): problem understanding, baseline, meaningful improvement, recommended approach, dry run, complexity, Python implementations with shared tests, and an interview paragraph. Slow baselines are intended only for tiny input tests. Python 3.10+; standard library only.

**[Full practice checklist](questions/README.md)** · [Back to Phase 02](../README.md)

Next: [Sliding Window](../03_sliding_window/).
