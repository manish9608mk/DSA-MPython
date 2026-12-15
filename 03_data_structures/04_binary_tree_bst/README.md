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

## 2. Must-do — 13 questions

- [Q01 — Binary Tree Inorder Traversal (LC 94)](questions/01_dfs_and_basic_tree_properties.ipynb) — **Easy**. Push left chain; pop node and visit; then enter right subtree.
- [Q02 — Binary Tree Preorder Traversal (LC 144)](questions/01_dfs_and_basic_tree_properties.ipynb) — **Easy**. Push right then left so left is popped first.
- [Q03 — Binary Tree Postorder Traversal (LC 145)](questions/01_dfs_and_basic_tree_properties.ipynb) — **Easy**. Schedule node for later visit, then right and left children.
- [Q04 — Maximum Depth of Binary Tree (LC 104)](questions/01_dfs_and_basic_tree_properties.ipynb) — **Easy**. Return 1+max(child heights), or count complete BFS levels.

- [Q05 — Binary Tree Level Order Traversal (LC 102)](questions/02_levels_and_views.ipynb) — **Medium**. BFS snapshot of current frontier size.

- [Q07 — Diameter of Binary Tree (LC 543)](questions/03_subtree_summaries.ipynb) — **Easy**. Return height, update global max with left+right.
- [Q08 — Balanced Binary Tree (LC 110)](questions/03_subtree_summaries.ipynb) — **Easy**. Use -1 sentinel for unbalanced subtree.
- [Q09 — Path Sum (LC 112)](questions/03_subtree_summaries.ipynb) — **Easy**. Subtract node value; test equality at leaves only.

- [Q11 — Search in a Binary Search Tree (LC 700)](questions/04_bst_search_and_updates.ipynb) — **Easy**. Compare key and discard opposite subtree.
- [Q12 — Validate Binary Search Tree (LC 98)](questions/04_bst_search_and_updates.ipynb) — **Medium**. Propagate exclusive ancestor bounds to children.
- [Q13 — Insert into a Binary Search Tree (LC 701)](questions/04_bst_search_and_updates.ipynb) — **Medium**. Iteratively follow comparisons until missing child, attach new node.

- [Q19 — Invert Binary Tree (LC 226)](questions/06_tree_transformations_and_matching.ipynb) — **Easy**. Iterative DFS or BFS with an explicit frontier.
- [Q20 — Same Tree (LC 100)](questions/06_tree_transformations_and_matching.ipynb) — **Easy**. Iterative paired DFS maintains the same contract: two missing nodes match; exactly one missing or unequal values fails; otherwise compare both matching child pairs.

## 3. Strengthening — 9 questions

- [Q06 — Binary Tree Right Side View (LC 199)](questions/02_levels_and_views.ipynb) — **Medium**. BFS left-to-right, retain only final node per level.

- [Q14 — Delete Node in a BST (LC 450)](questions/04_bst_search_and_updates.ipynb) — **Medium**. Two children: replace key with inorder successor and delete successor from right subtree.
- [Q15 — Kth Smallest Element in a BST (LC 230)](questions/04_bst_search_and_updates.ipynb) — **Medium**. Explicit inorder stack; decrement k only on visiting a node.

- [Q16 — Lowest Common Ancestor of a Binary Tree (LC 236)](questions/05_lca_construction_and_design.ipynb) — **Medium**. Return target/current split or nonempty child result.

- [Q21 — Subtree of Another Tree (LC 572)](questions/06_tree_transformations_and_matching.ipynb) — **Easy**. Use KMP on preorder tokens including null markers.
- [Q22 — Flatten Binary Tree to Linked List (LC 114)](questions/06_tree_transformations_and_matching.ipynb) — **Medium**. Constant-space predecessor rewiring: when current has a left subtree, find its rightmost node, attach current.right there, move current.left to current.right, clear left.
- [Q23 — Count Good Nodes in Binary Tree (LC 1448)](questions/07_tree_path_state_and_dp.ipynb) — **Medium**. Use DFS stack of (node, ancestor maximum).
- [Q26 — Binary Tree Zigzag Level Order Traversal (LC 103)](questions/08_tree_views_and_distance.ipynb) — **Medium**. Place each dequeued node directly into index i or width-1-i depending on depth parity.
- [Q29 — Lowest Common Ancestor of a Binary Search Tree (LC 235)](questions/09_bst_lca.ipynb) — **Medium**. Use BST ordering: if both targets smaller, descend left; if both larger, descend right; otherwise current splits them or equals one target, making it their deepest common ancestor.

## 4. Advanced / prerequisites — 7 questions

- [Q10 — Binary Tree Maximum Path Sum (LC 124)](questions/03_subtree_summaries.ipynb) — **Hard**. Ignore negative child gains, update answer with both gains + node, return node + larger gain.

- [Q17 — Construct Binary Tree from Preorder and Inorder Traversal (LC 105)](questions/05_lca_construction_and_design.ipynb) — **Medium**. Moving preorder cursor and half-open inorder interval partition.
- [Q18 — Serialize and Deserialize Binary Tree (LC 297)](questions/05_lca_construction_and_design.ipynb) — **Hard**. Preorder with null tokens; decoder recursively consumes exactly one subtree.

- [Q24 — Path Sum III (LC 437)](questions/07_tree_path_state_and_dp.ipynb) — **Medium**. Maintain frequency of ancestor prefix sums, initially {0:1}.
- [Q25 — House Robber III (LC 337)](questions/07_tree_path_state_and_dp.ipynb) — **Medium**. Postorder returns (skip,take).
- [Q27 — Vertical Order Traversal of a Binary Tree (LC 987)](questions/08_tree_views_and_distance.ipynb) — **Hard**. Alternatively BFS into column buckets of (row,value), sort column keys and each bucket.
- [Q28 — All Nodes Distance K in Binary Tree (LC 863)](questions/08_tree_views_and_distance.ipynb) — **Medium**. Alternative recursive distance propagation: search target, collect descendants at remaining distance; on unwinding, visit opposite subtree only at required depth.

## 5. Connect and verify mastery

[Recursion](../../01_foundations/05_recursion/README.md) — subtree contracts; [Stack](../02_stack_monotonic_stack/README.md) — explicit traversal frames; [Queue](../03_queue_deque/README.md) — BFS levels; [Binary Search](../../02_core_problem_solving_patterns/05_binary_search/README.md) — ordered elimination. Explain node identity, height vs width, postorder summaries, global BST bounds, deletion cases and null markers. Draw skewed, complete and empty trees; avoid assuming O(log n) for arbitrary BSTs.

[Practice roadmap](questions/README.md) · [Revision](concepts/06_detailed_revision_cheatsheet.ipynb) · [Phase 03](../README.md)
