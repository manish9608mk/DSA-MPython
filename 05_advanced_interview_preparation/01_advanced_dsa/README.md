# Advanced DSA — Python learning roadmap

**7 concept/revision notebooks · 4 practice notebooks · 12 questions.**

Prerequisites: prefix sums, binary search, trees, graphs, heaps. Learn range-query trade-offs, graph invariants and repeated ancestor queries.

## 1. Concept study order

- [00 beginner foundations](concepts/00_beginner_foundations.ipynb)
- [01 fenwick tree](concepts/01_fenwick_tree.ipynb)
- [02 segment tree](concepts/02_segment_tree.ipynb)
- [03 sparse table and sqrt decomposition](concepts/03_sparse_table_and_sqrt_decomposition.ipynb)
- [04 advanced graph algorithms](concepts/04_advanced_graph_algorithms.ipynb)
- [05 lca binary lifting and next steps](concepts/05_lca_binary_lifting_and_next_steps.ipynb)
- [99 detailed revision cheatsheet](concepts/99_detailed_revision_cheatsheet.ipynb)

## 2. Must-do — 3 questions

- [Q01 — Range Sum Query - Mutable (LC 307)](questions/01_fenwick_and_rank.ipynb) — **Medium**. Use Fenwick sums; assignment adds the difference new-old. Each internal block stores its exact interval sum.
- [Q04 — Mutable range sum — segment tree](questions/02_segment_and_static_ranges.ipynb) — **Guided**. Each node equals sum of its children; query decomposes requested interval into disjoint stored segments. Assignment repairs ancestors.
- [Q08 — Strongly Connected Components — Kosaraju](questions/03_graph_connectivity_and_euler.ipynb) — **Guided**. First DFS records completion order. Process vertices in decreasing finish order in transpose; each traversal stays in one new SCC, by condensation DAG ordering.

## 3. Strengthening — 4 questions

- [Q02 — Count of Smaller Numbers After Self (LC 315)](questions/01_fenwick_and_rank.ipynb) — **Hard**. Compress distinct values, scan right to left, query count of ranks strictly below current, then insert current rank. Equal values must not count.
- [Q06 — Static range minimum — sparse table](questions/02_segment_and_static_ranges.ipynb) — **Guided**. Store min for each interval of length 2^k. Cover query by two possibly overlapping largest blocks; overlap harmless because min idempotent.
- [Q07 — Range sum with square-root decomposition](questions/02_segment_and_static_ranges.ipynb) — **Guided**. Divide into blocks of size about sqrt(n); sum full blocks directly and scan boundary elements. Assignment updates one block by delta.
- [Q11 — Kth Ancestor of a Tree Node (LC 1483)](questions/04_binary_lifting.ipynb) — **Hard**. up[b][v] is 2^b-th ancestor; compose powers of two. If a jump reaches -1 stop. k>=n impossible.

## 4. Advanced / prerequisites — 5 questions

- [Q03 — Reverse Pairs (LC 493)](questions/01_fenwick_and_rank.ipynb) — **Hard**. Scan right-to-left; Fenwick contains suffix values. Count y with 2*y<x via bisect_left(sorted doubled keys,x), then insert doubled current value.
- [Q05 — Range addition and range sum — lazy propagation](questions/02_segment_and_static_ranges.ipynb) — **Guided**. A node sum already includes its pending additive tag; descendants may not. Before partial descent push tag to children weighted by their lengths. Recombine after updates.
- [Q09 — Critical Connections in a Network (LC 1192)](questions/03_graph_connectivity_and_euler.ipynb) — **Hard**. For DFS tree edge u→v, low[v]>tin[u] iff v subtree cannot reach u or its ancestor without that edge. Skip only the exact parent edge.
- [Q10 — Reconstruct Itinerary (LC 332)](questions/03_graph_connectivity_and_euler.ipynb) — **Hard**. Hierholzer: consume smallest unused outgoing edge, append vertex only when no outgoing edges remain; reverse postorder to splice circuits. Do not output greedy visits immediately.
- [Q12 — Lowest common ancestor — repeated tree queries](questions/04_binary_lifting.ipynb) — **Guided**. Lift deeper node by depth difference; then from largest jump downward lift both only when ancestors differ. Their parents become LCA.

## 5. Mastery checklist

Derive each invariant; state preprocessing, update, query and memory separately. Explain when prefix sum is preferable and when binary lifting is worthwhile. Run shared tests before moving on.

[Practice](questions/README.md) · [Revision](concepts/99_detailed_revision_cheatsheet.ipynb) · [Study standard](../../00_guide/dsa_study_format.md) · [Phase 05](../README.md)
