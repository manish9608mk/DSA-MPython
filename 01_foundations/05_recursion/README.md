# Recursion in Python — DSA learning roadmap

## 1. Concept study order

| Order | Notebook | What to learn |
|---|---|---|
| 00 | [recursion and python basics](concepts/00_recursion_and_python_basics.ipynb) | Start from zero: functions, contracts, base cases, progress, call-stack diagrams, induction, return conventions and basic drills. |
| 01 | [linear recursion and state](concepts/01_linear_recursion_and_state.ipynb) | Digit reduction, parameters, return values, head/tail recursion, index-based calls, slicing costs, all occurrences and two-pointer recursion. |
| 02 | [call stack unwinding and nested data](concepts/02_call_stack_unwinding_and_nested_data.ipynb) | Pending work, stack reversal, shared state, explicit iterator/frame stacks, debugging, mutual recursion and structural DFS preview. |
| 03 | [recursion trees and complexity](concepts/03_recursion_trees_and_complexity.ipynb) | Count calls vs maximum depth, solve recurrence relations by levels, Master theorem, worked complexity examples and output-sensitive analysis. |
| 04 | [halving and divide and conquer](concepts/04_halving_and_divide_and_conquer.ipynb) | Binary search, fast exponentiation, merge sort, segment summaries, combine-step derivation and Karatsuba preview. |
| 05 | [memoization and dynamic programming bridge](concepts/05_memoization_and_dynamic_programming_bridge.ipynb) | Repeated states, manual dictionary, cache decorators, top-down vs bottom-up, rolling variables and Fibonacci fast doubling. |
| 06 | [branching recursion and backtracking bridge](concepts/06_branching_recursion_and_backtracking_bridge.ipynb) | Take/skip, permutations, fixed-size combinations, existence/count/enumeration, signed subsequence sums, pruning, path restoration and Hanoi. |
| 07 | [detailed revision cheatsheet](concepts/07_detailed_revision_cheatsheet.ipynb) | Recursion templates, base/return table, correctness proof, recurrence shortcuts, debugging reference and final self-test. |

Study 00 and 01 first. Trace calls on paper before running the examples. Read 02 to understand pending work and nested data, then 03 before analyzing divide-and-conquer, memoization and branching in 04–06. Use 07 for revision after practice. All examples use Python's standard library. Karatsuba, trampolines and fast doubling are optional extensions on the first pass.

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 19 |
| Strengthening | 5 |
| Advanced / prerequisites | 4 |

These are previews, not prerequisites for finishing the Recursion foundation. Revisit them after the corresponding dedicated chapters. Merge sort, binary search, maximum subarray and majority element intentionally revisit other topics from a recursive perspective; focus on deriving the recurrence rather than memorizing duplicate code.

## 3. Revision notes

First finish the 19 must-do and 5 strengthening questions. Each question has all meaningful approaches in one code cell, shared assertions, a dry run and a single simple-English interview paragraph. For recursion, the practical optimal solution may be iterative. Completing a fixed question list is not a guarantee of mastery.

[Study standard](../../00_guide/dsa_study_format.md) · [Back to Foundations](../README.md)

Next: [Core problem-solving patterns](../../02_core_problem_solving_patterns/README.md), beginning with Sorting.
