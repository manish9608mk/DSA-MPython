# Advanced DSA — full practice checklist

[Concept roadmap](../README.md) · [Revision](../concepts/99_detailed_revision_cheatsheet.ipynb)

## Stage A — 3 must-do questions

- [Q01 — Range Sum Query - Mutable (LC 307)](01_fenwick_and_rank.ipynb) — **Medium**. Use Fenwick sums; assignment adds the difference new-old. Each internal block stores its exact interval sum. [Concept](../concepts/01_fenwick_tree.ipynb).
- [Q04 — Mutable range sum — segment tree](02_segment_and_static_ranges.ipynb) — **Guided**. Each node equals sum of its children; query decomposes requested interval into disjoint stored segments. Assignment repairs ancestors. [Concept](../concepts/02_segment_tree.ipynb).
- [Q08 — Strongly Connected Components — Kosaraju](03_graph_connectivity_and_euler.ipynb) — **Guided**. First DFS records completion order. Process vertices in decreasing finish order in transpose; each traversal stays in one new SCC, by condensation DAG ordering. [Concept](../concepts/04_advanced_graph_algorithms.ipynb).

## Stage B — 4 strengthening questions

- [Q02 — Count of Smaller Numbers After Self (LC 315)](01_fenwick_and_rank.ipynb) — **Hard**. Compress distinct values, scan right to left, query count of ranks strictly below current, then insert current rank. Equal values must not count. [Concept](../concepts/01_fenwick_tree.ipynb).
- [Q06 — Static range minimum — sparse table](02_segment_and_static_ranges.ipynb) — **Guided**. Store min for each interval of length 2^k. Cover query by two possibly overlapping largest blocks; overlap harmless because min idempotent. [Concept](../concepts/02_segment_tree.ipynb).
- [Q07 — Range sum with square-root decomposition](02_segment_and_static_ranges.ipynb) — **Guided**. Divide into blocks of size about sqrt(n); sum full blocks directly and scan boundary elements. Assignment updates one block by delta. [Concept](../concepts/02_segment_tree.ipynb).
- [Q11 — Kth Ancestor of a Tree Node (LC 1483)](04_binary_lifting.ipynb) — **Hard**. up[b][v] is 2^b-th ancestor; compose powers of two. If a jump reaches -1 stop. k>=n impossible. [Concept](../concepts/05_lca_binary_lifting_and_next_steps.ipynb).

## Stage C — 5 prerequisite-based applications

- [Q03 — Reverse Pairs (LC 493)](01_fenwick_and_rank.ipynb) — **Hard**. Scan right-to-left; Fenwick contains suffix values. Count y with 2*y<x via bisect_left(sorted doubled keys,x), then insert doubled current value. [Concept](../concepts/01_fenwick_tree.ipynb).
- [Q05 — Range addition and range sum — lazy propagation](02_segment_and_static_ranges.ipynb) — **Guided**. A node sum already includes its pending additive tag; descendants may not. Before partial descent push tag to children weighted by their lengths. Recombine after updates. [Concept](../concepts/02_segment_tree.ipynb).
- [Q09 — Critical Connections in a Network (LC 1192)](03_graph_connectivity_and_euler.ipynb) — **Hard**. For DFS tree edge u→v, low[v]>tin[u] iff v subtree cannot reach u or its ancestor without that edge. Skip only the exact parent edge. [Concept](../concepts/04_advanced_graph_algorithms.ipynb).
- [Q10 — Reconstruct Itinerary (LC 332)](03_graph_connectivity_and_euler.ipynb) — **Hard**. Hierholzer: consume smallest unused outgoing edge, append vertex only when no outgoing edges remain; reverse postorder to splice circuits. Do not output greedy visits immediately. [Concept](../concepts/04_advanced_graph_algorithms.ipynb).
- [Q12 — Lowest common ancestor — repeated tree queries](04_binary_lifting.ipynb) — **Guided**. Lift deeper node by depth difference; then from largest jump downward lift both only when ancestors differ. Their parents become LCA. [Concept](../concepts/05_lca_binary_lifting_and_next_steps.ipynb).

[Study standard](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
