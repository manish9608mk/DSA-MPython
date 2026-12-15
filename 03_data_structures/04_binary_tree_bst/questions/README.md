# Binary Tree & BST — practice

[Concept roadmap](../README.md) · [Revision](../concepts/06_detailed_revision_cheatsheet.ipynb)

Attempt independently, draw references and call returns, then run tests.

## Stage A — 13 must-do questions

### DFS traversal and basic properties

Read [concept 1](../concepts/01_dfs_traversals_and_recursion.ipynb).

- [Q01 — Binary Tree Inorder Traversal (LC 94)](01_dfs_and_basic_tree_properties.ipynb) — **Easy**. Push left chain; pop node and visit; then enter right subtree.
- [Q02 — Binary Tree Preorder Traversal (LC 144)](01_dfs_and_basic_tree_properties.ipynb) — **Easy**. Push right then left so left is popped first.
- [Q03 — Binary Tree Postorder Traversal (LC 145)](01_dfs_and_basic_tree_properties.ipynb) — **Easy**. Schedule node for later visit, then right and left children.
- [Q04 — Maximum Depth of Binary Tree (LC 104)](01_dfs_and_basic_tree_properties.ipynb) — **Easy**. Return 1+max(child heights), or count complete BFS levels.

### Level order and tree views

Read [concept 2](../concepts/02_bfs_levels_and_views.ipynb).

- [Q05 — Binary Tree Level Order Traversal (LC 102)](02_levels_and_views.ipynb) — **Medium**. BFS snapshot of current frontier size.

### Subtree summaries and path reasoning

Read [concept 3](../concepts/03_subtree_information_and_tree_dp.ipynb).

- [Q07 — Diameter of Binary Tree (LC 543)](03_subtree_summaries.ipynb) — **Easy**. Return height, update global max with left+right.
- [Q08 — Balanced Binary Tree (LC 110)](03_subtree_summaries.ipynb) — **Easy**. Use -1 sentinel for unbalanced subtree.
- [Q09 — Path Sum (LC 112)](03_subtree_summaries.ipynb) — **Easy**. Subtract node value; test equality at leaves only.

### BST search, validation and updates

Read [concept 4](../concepts/04_bst_invariants_search_insert_delete.ipynb).

- [Q11 — Search in a Binary Search Tree (LC 700)](04_bst_search_and_updates.ipynb) — **Easy**. Compare key and discard opposite subtree.
- [Q12 — Validate Binary Search Tree (LC 98)](04_bst_search_and_updates.ipynb) — **Medium**. Propagate exclusive ancestor bounds to children.
- [Q13 — Insert into a Binary Search Tree (LC 701)](04_bst_search_and_updates.ipynb) — **Medium**. Iteratively follow comparisons until missing child, attach new node.

### Additional practice

- [Q19 — Invert Binary Tree (LC 226)](06_tree_transformations_and_matching.ipynb) — **Easy**. Iterative DFS or BFS with an explicit frontier. [Concept](../concepts/01_dfs_traversals_and_recursion.ipynb).
- [Q20 — Same Tree (LC 100)](06_tree_transformations_and_matching.ipynb) — **Easy**. Iterative paired DFS maintains the same contract: two missing nodes match; exactly one missing or unequal values fails; otherwise compare both matching child pairs. [Concept](../concepts/01_dfs_traversals_and_recursion.ipynb).

## Stage B — 9 strengthening questions

### Level order and tree views

Read [concept 2](../concepts/02_bfs_levels_and_views.ipynb).

- [Q06 — Binary Tree Right Side View (LC 199)](02_levels_and_views.ipynb) — **Medium**. BFS left-to-right, retain only final node per level.

### BST search, validation and updates

Read [concept 4](../concepts/04_bst_invariants_search_insert_delete.ipynb).

- [Q14 — Delete Node in a BST (LC 450)](04_bst_search_and_updates.ipynb) — **Medium**. Two children: replace key with inorder successor and delete successor from right subtree.
- [Q15 — Kth Smallest Element in a BST (LC 230)](04_bst_search_and_updates.ipynb) — **Medium**. Explicit inorder stack; decrement k only on visiting a node.

### LCA, reconstruction and serialization

Read [concept 5](../concepts/05_lca_construction_and_serialization.ipynb).

- [Q16 — Lowest Common Ancestor of a Binary Tree (LC 236)](05_lca_construction_and_design.ipynb) — **Medium**. Return target/current split or nonempty child result.

### Additional practice

- [Q21 — Subtree of Another Tree (LC 572)](06_tree_transformations_and_matching.ipynb) — **Easy**. Use KMP on preorder tokens including null markers. [Concept](../concepts/01_dfs_traversals_and_recursion.ipynb).
- [Q22 — Flatten Binary Tree to Linked List (LC 114)](06_tree_transformations_and_matching.ipynb) — **Medium**. Constant-space predecessor rewiring: when current has a left subtree, find its rightmost node, attach current.right there, move current.left to current.right, clear left. [Concept](../concepts/01_dfs_traversals_and_recursion.ipynb).
- [Q23 — Count Good Nodes in Binary Tree (LC 1448)](07_tree_path_state_and_dp.ipynb) — **Medium**. Use DFS stack of (node, ancestor maximum). [Concept](../concepts/03_subtree_information_and_tree_dp.ipynb).
- [Q26 — Binary Tree Zigzag Level Order Traversal (LC 103)](08_tree_views_and_distance.ipynb) — **Medium**. Place each dequeued node directly into index i or width-1-i depending on depth parity. [Concept](../concepts/02_bfs_levels_and_views.ipynb).
- [Q29 — Lowest Common Ancestor of a Binary Search Tree (LC 235)](09_bst_lca.ipynb) — **Medium**. Use BST ordering: if both targets smaller, descend left; if both larger, descend right; otherwise current splits them or equals one target, making it their deepest common ancestor. [Concept](../concepts/04_bst_invariants_search_insert_delete.ipynb).

## Stage C — 7 prerequisite-based applications

### Subtree summaries and path reasoning

Read [concept 3](../concepts/03_subtree_information_and_tree_dp.ipynb).

- [Q10 — Binary Tree Maximum Path Sum (LC 124)](03_subtree_summaries.ipynb) — **Hard**. Ignore negative child gains, update answer with both gains + node, return node + larger gain.

### LCA, reconstruction and serialization

Read [concept 5](../concepts/05_lca_construction_and_serialization.ipynb).

- [Q17 — Construct Binary Tree from Preorder and Inorder Traversal (LC 105)](05_lca_construction_and_design.ipynb) — **Medium**. Moving preorder cursor and half-open inorder interval partition.
- [Q18 — Serialize and Deserialize Binary Tree (LC 297)](05_lca_construction_and_design.ipynb) — **Hard**. Preorder with null tokens; decoder recursively consumes exactly one subtree.

### Additional practice

- [Q24 — Path Sum III (LC 437)](07_tree_path_state_and_dp.ipynb) — **Medium**. Maintain frequency of ancestor prefix sums, initially {0:1}. [Concept](../concepts/03_subtree_information_and_tree_dp.ipynb).
- [Q25 — House Robber III (LC 337)](07_tree_path_state_and_dp.ipynb) — **Medium**. Postorder returns (skip,take). [Concept](../concepts/03_subtree_information_and_tree_dp.ipynb).
- [Q27 — Vertical Order Traversal of a Binary Tree (LC 987)](08_tree_views_and_distance.ipynb) — **Hard**. Alternatively BFS into column buckets of (row,value), sort column keys and each bucket. [Concept](../concepts/02_bfs_levels_and_views.ipynb).
- [Q28 — All Nodes Distance K in Binary Tree (LC 863)](08_tree_views_and_distance.ipynb) — **Medium**. Alternative recursive distance propagation: search target, collect descendants at remaining distance; on unwinding, visit opposite subtree only at required depth. [Concept](../concepts/02_bfs_levels_and_views.ipynb).

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
