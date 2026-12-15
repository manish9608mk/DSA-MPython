# Binary Tree & BST — practice

[Concept roadmap](../README.md) · [Revision](../concepts/06_detailed_revision_cheatsheet.ipynb)

Attempt independently, draw references and call returns, then run tests.

## Stage A — 11 must-do questions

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

## Stage B — 4 strengthening questions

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

## Stage C — 3 prerequisite-based applications

### Subtree summaries and path reasoning

Read [concept 3](../concepts/03_subtree_information_and_tree_dp.ipynb).

- [Q10 — Binary Tree Maximum Path Sum (LC 124)](03_subtree_summaries.ipynb) — **Hard**. Ignore negative child gains, update answer with both gains + node, return node + larger gain.

### LCA, reconstruction and serialization

Read [concept 5](../concepts/05_lca_construction_and_serialization.ipynb).

- [Q17 — Construct Binary Tree from Preorder and Inorder Traversal (LC 105)](05_lca_construction_and_design.ipynb) — **Medium**. Moving preorder cursor and half-open inorder interval partition.
- [Q18 — Serialize and Deserialize Binary Tree (LC 297)](05_lca_construction_and_design.ipynb) — **Hard**. Preorder with null tokens; decoder recursively consumes exactly one subtree.

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
