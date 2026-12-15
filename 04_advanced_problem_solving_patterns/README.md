# Phase 04 — Advanced Problem-Solving Patterns

Build on Foundations, Core Patterns and Data Structures. Learn to search decision spaces, represent compact states, prove greedy choices, traverse graphs and derive dynamic programs.

**6 chapters · 49 concept/revision notebooks · 36 practice notebooks · 106 question entries**

[Full roadmap](../README.md) | [Previous phase](../03_data_structures/README.md) | [Study format](../00_guide/dsa_study_format.md)

## 1. Recommended learning order

| Order | Chapter | Concepts / revision | Practice notebooks | Questions |
|---:|---|---:|---:|---:|
| 01 | [Backtracking](01_backtracking/README.md) | 8 | 4 | 13 |
| 02 | [Bit Manipulation](02_bit_manipulation/README.md) | 6 | 4 | 12 |
| 03 | [Trie](03_trie/README.md) | 6 | 3 | 9 |
| 04 | [Greedy & Intervals](04_greedy_intervals/README.md) | 8 | 4 | 13 |
| 05 | [Graphs](05_graphs/README.md) | 10 | 10 | 27 |
| 06 | [Dynamic Programming](06_dynamic_programming/README.md) | 11 | 11 | 32 |
| **Total** | | **49** | **36** | **106** |

## 2. What you will learn

| Chapter | Essential skills | Advanced applications |
|---|---|---|
| Backtracking | Choose/explore/undo, subsets, combinations, permutations | Constraints, duplicate pruning, N-Queens |
| Bit Manipulation | Binary representation, XOR, masks, popcount | Fixed-width arithmetic, Gray code |
| Trie | Shared prefixes, terminal markers, insertion and lookup | Wildcards, binary XOR trie, grid word search |
| Greedy & Intervals | Exchange arguments, reachability, interval ordering | Sweep line, scheduling, two-direction constraints |
| Graphs | Representation, BFS/DFS, grid traversal, topological order, DSU | Weighted paths, spanning trees, bipartite coloring |
| Dynamic Programming | State, recurrence, base cases, memoization, tabulation | Knapsack, strings, grid, interval, state machine, bitmask and digit DP |

## 3. Practice priorities

| Chapter | Must-do | Strengthening | Advanced / prerequisites | Practice roadmap |
|---|---:|---:|---:|---|
| Backtracking | 7 | 4 | 2 | [Question-wise roadmap](01_backtracking/questions/README.md) |
| Bit Manipulation | 5 | 6 | 1 | [Question-wise roadmap](02_bit_manipulation/questions/README.md) |
| Trie | 3 | 3 | 3 | [Question-wise roadmap](03_trie/questions/README.md) |
| Greedy & Intervals | 5 | 6 | 2 | [Question-wise roadmap](04_greedy_intervals/questions/README.md) |
| Graphs | 9 | 8 | 10 | [Question-wise roadmap](05_graphs/questions/README.md) |
| Dynamic Programming | 8 | 12 | 12 | [Question-wise roadmap](06_dynamic_programming/questions/README.md) |
| **Total** | **37** | **39** | **30** | **106 entries** |

Must-do establishes essential patterns, Strengthening strengthens transfer, and Advanced / prerequisites contains advanced or prerequisite-based applications. Repeated questions across phases teach different methods. Practice collections are curated rather than exhaustive.

## 4. Study workflow

1. Read the beginner foundations and related concept notebook.
2. Draw the decision tree, graph, state transition or ordering invariant.
3. Attempt the task independently; derive the direct approach first.
4. Prove the improvement, including any pruning, greedy exchange or DP recurrence.
5. Run the supplied Python assertions and test additional edge cases.
6. Analyze time and space including output, recursion, preprocessing, and integer bit length where relevant.
7. Revise and attempt unfamiliar variations.

## 5. Quick revision links

| Chapter | Start here | Revision |
|---|---|---|
| Backtracking | [Beginner foundations](01_backtracking/concepts/00_beginner_foundations.ipynb) | [Cheat sheet](01_backtracking/concepts/07_detailed_revision_cheatsheet.ipynb) |
| Bit Manipulation | [Beginner foundations](02_bit_manipulation/concepts/00_beginner_foundations.ipynb) | [Cheat sheet](02_bit_manipulation/concepts/05_detailed_revision_cheatsheet.ipynb) |
| Trie | [Beginner foundations](03_trie/concepts/00_beginner_foundations.ipynb) | [Cheat sheet](03_trie/concepts/05_detailed_revision_cheatsheet.ipynb) |
| Greedy & Intervals | [Beginner foundations](04_greedy_intervals/concepts/00_beginner_foundations.ipynb) | [Cheat sheet](04_greedy_intervals/concepts/07_detailed_revision_cheatsheet.ipynb) |
| Graphs | [Beginner foundations](05_graphs/concepts/00_beginner_foundations.ipynb) | [Cheat sheet](05_graphs/concepts/09_detailed_revision_cheatsheet.ipynb) |
| Dynamic Programming | [Beginner foundations](06_dynamic_programming/concepts/00_beginner_foundations.ipynb) | [Cheat sheet](06_dynamic_programming/concepts/10_detailed_revision_cheatsheet.ipynb) |

## 6. Choose the pattern by the contract

| Signal | Candidate |
|---|---|
| Enumerate all feasible choices | Backtracking |
| Independent binary flags or compact subsets | Bit manipulation |
| Many prefix queries | Trie |
| A provably safe local choice | Greedy |
| Relationships or transitions between vertices | Graph traversal / shortest paths |
| Repeated sufficient subproblem states | Dynamic programming |

## 7. Verification and next phase

The roadmaps and question counts are checked against the repository structure. All 344 notebooks passed the local runtime audit reported for commit `5961593` (zero failures). Passing the supplied assertions does not prove correctness for every possible input. Alternative approaches are explained, with executable comparisons where provided.

Continue to [Phase 05 — Advanced Interview Preparation](../05_advanced_interview_preparation/).

[Return to full roadmap](../README.md)
