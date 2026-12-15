# Phase 03 — Data Structures

Learn how data representation affects algorithm design. Build each structure from its basic operations, trace invariants, compare alternatives, and verify solutions with small test cases.

**5 chapters · 30 concept/revision notebooks · 28 practice notebooks · 94 question entries**

[Full DSA roadmap](../README.md) | [Previous phase](../02_core_problem_solving_patterns/README.md) | [Study format](../00_guide/dsa_study_format.md)

## 1. Recommended learning order

| Order | Chapter | Concepts / revision | Practice notebooks | Questions |
|---:|---|---:|---:|---:|
| 01 | [Linked List](01_linked_list/README.md) | 6 | 5 | 19 |
| 02 | [Stack & Monotonic Stack](02_stack_monotonic_stack/README.md) | 6 | 5 | 18 |
| 03 | [Queue & Deque](03_queue_deque/README.md) | 5 | 5 | 12 |
| 04 | [Binary Tree & BST](04_binary_tree_bst/README.md) | 7 | 9 | 29 |
| 05 | [Heap & Priority Queue](05_heap_priority_queue/README.md) | 6 | 4 | 16 |
| **Total** | | **30** | **28** | **94** |

## 2. What you will learn

| Chapter | Essential skills | Advanced applications |
|---|---|---|
| Linked List | References, dummy nodes, reversal, runner and gap pointers, merging | Random links, LRU, restoration |
| Stack | LIFO, matching, expressions, monotonic candidates, spans | Histogram, contributions, decoding |
| Queue & Deque | FIFO, circular buffers, amortization, BFS | Monotonic deques, DP optimization |
| Binary Tree & BST | Hierarchy, DFS/BFS, subtree summaries, global ordering, updates | LCA, construction, serialization, maximum path sum |
| Heap & Priority Queue | Heap invariant, sift, heapify, top-k, merging | Two heaps, scheduling, lazy deletion |

## 3. Practice priorities

| Chapter | Must-do | Strengthening | Advanced / prerequisites | Practice roadmap |
|---|---:|---:|---:|---|
| Linked List | 9 | 6 | 4 | [Question-wise roadmap](01_linked_list/questions/README.md) |
| Stack & Monotonic Stack | 7 | 4 | 7 | [Question-wise roadmap](02_stack_monotonic_stack/questions/README.md) |
| Queue & Deque | 6 | 4 | 2 | [Question-wise roadmap](03_queue_deque/questions/README.md) |
| Binary Tree & BST | 13 | 9 | 7 | [Question-wise roadmap](04_binary_tree_bst/questions/README.md) |
| Heap & Priority Queue | 5 | 5 | 6 | [Question-wise roadmap](05_heap_priority_queue/questions/README.md) |
| **Total** | **40** | **28** | **26** | **94 entries** |

Must-do builds core skills; Strengthening tests transfer; Advanced / prerequisites includes harder or prerequisite-based applications. Some entries revisit earlier problems from a data-structure perspective.

## 4. Study workflow

1. Read the concept and draw the representation and state.
2. Trace a small example before running code.
3. Attempt a direct solution and identify unnecessary work.
4. Derive the optimized invariant and justify each state update.
5. Run assertions and add edge cases. Compare against a small reference implementation where provided.
6. Explain time, auxiliary space, output space and amortization separately.
7. Revise using the cheat sheet, then solve unfamiliar variations.

Follow the [five-section study standard](../00_guide/dsa_study_format.md). Use Python 3.10+; slow baselines are intended for tiny inputs.

## 5. Quick revision links

| Chapter | Start here | Revision |
|---|---|---|
| Linked List | [Introduction](01_linked_list/concepts/00_linked_list_and_python_basics.ipynb) | [Cheat sheet](01_linked_list/concepts/05_detailed_revision_cheatsheet.ipynb) |
| Stack & Monotonic Stack | [Introduction](02_stack_monotonic_stack/concepts/00_stack_and_python_basics.ipynb) | [Cheat sheet](02_stack_monotonic_stack/concepts/05_detailed_revision_cheatsheet.ipynb) |
| Queue & Deque | [Introduction](03_queue_deque/concepts/00_queue_deque_and_python_basics.ipynb) | [Cheat sheet](03_queue_deque/concepts/04_detailed_revision_cheatsheet.ipynb) |
| Binary Tree & BST | [Introduction](04_binary_tree_bst/concepts/00_tree_and_python_basics.ipynb) | [Cheat sheet](04_binary_tree_bst/concepts/06_detailed_revision_cheatsheet.ipynb) |
| Heap & Priority Queue | [Introduction](05_heap_priority_queue/concepts/00_heap_and_python_basics.ipynb) | [Cheat sheet](05_heap_priority_queue/concepts/05_detailed_revision_cheatsheet.ipynb) |

## 6. Choose a structure by its operations

| Requirement | Candidate |
|---|---|
| Relink known neighbors | Linked list |
| Most recent unresolved item | Stack |
| Earliest discovered item | Queue |
| Both-end expiry and dominance | Deque |
| Hierarchical subtree summaries | Binary tree |
| Ordered search and updates | BST (cost depends on height) |
| Repeated minimum/maximum extraction | Heap |

## 7. Next phase

Continue to [Advanced Problem-Solving Patterns](../04_advanced_problem_solving_patterns/) after mastering the core structures.

[Return to full DSA roadmap](../README.md)
