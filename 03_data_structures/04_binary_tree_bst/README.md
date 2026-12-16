# Binary Tree & BST in Python — DSA learning roadmap

**7 concept/revision notebooks · 9 practice notebooks · 29 question entries.**

Study hierarchy, recursive contracts, DFS/BFS, subtree summaries, global BST ordering, reconstruction and design. Prerequisites: Recursion, Stack, Queue, Binary Search.

## 1. Concept study order

| Order | Notebook |
|---|---|
| 00 | [Binary trees — nodes, hierarchy and terminology](concepts/00_tree_and_python_basics.ipynb) |
| 01 | [Depth-first traversals — preorder, inorder, postorder](concepts/01_dfs_traversals_and_recursion.ipynb) |
| 02 | [Breadth-first traversal, levels and views](concepts/02_bfs_levels_and_views.ipynb) |
| 03 | [Subtree summaries — height, diameter and balance](concepts/03_subtree_information_and_tree_dp.ipynb) |
| 04 | [Binary search trees — global ordering and updates](concepts/04_bst_invariants_search_insert_delete.ipynb) |
| 05 | [LCA, construction and serialization](concepts/05_lca_construction_and_serialization.ipynb) |
| 06 | [Binary Tree & BST — detailed revision](concepts/06_detailed_revision_cheatsheet.ipynb) |

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 13 |
| Strengthening | 9 |
| Advanced / prerequisites | 7 |

## 3. Connections and key concepts

[Recursion](../../01_foundations/05_recursion/README.md) — subtree contracts; [Stack](../02_stack_monotonic_stack/README.md) — explicit traversal frames; [Queue](../03_queue_deque/README.md) — BFS levels; [Binary Search](../../02_core_problem_solving_patterns/05_binary_search/README.md) — ordered elimination. Explain node identity, height vs width, postorder summaries, global BST bounds, deletion cases and null markers. Draw skewed, complete and empty trees; avoid assuming O(log n) for arbitrary BSTs.

[Revision](concepts/06_detailed_revision_cheatsheet.ipynb) · [Phase 03](../README.md)
