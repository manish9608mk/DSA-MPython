# Graphs — practice

[Concept roadmap](../README.md) · [Revision](../concepts/99_detailed_revision_cheatsheet.ipynb)

## Stage A — 8 must-do questions

- [Q01 — Find if Path Exists in Graph (LC 1971)](01_traversal_and_components.ipynb) — **Easy**. BFS marks on enqueue, explores each reachable vertex once, stops on target. Every discovered node has a path from s. [Concept](../concepts/02_bfs_dfs_traversal.ipynb).
- [Q02 — Number of Provinces (LC 547)](01_traversal_and_components.ipynb) — **Medium**. Each new traversal starts exactly one previously unseen component; scan matrix rows directly. [Concept](../concepts/02_bfs_dfs_traversal.ipynb).
- [Q04 — Number of Islands (LC 200)](02_grid_and_multisource.ipynb) — **Medium**. Start flood traversal for each unvisited land cell. Mark at insertion, so each land cell belongs to exactly one counted component. [Concept](../concepts/03_grid_graph_problems.ipynb).
- [Q06 — Rotting Oranges (LC 994)](02_grid_and_multisource.ipynb) — **Medium**. All rotten cells start at time zero; enqueue each newly reached fresh cell once. The last discovery time is the answer unless fresh remain. [Concept](../concepts/03_grid_graph_problems.ipynb).
- [Q07 — Course Schedule (LC 207)](03_topological_order.ipynb) — **Medium**. Kahn queue starts with indegree zero. Removing a completed course reduces dependents' indegrees. A residual graph with no zero-indegree node contains a cycle. [Concept](../concepts/04_cycle_detection_and_topological_sort.ipynb).
- [Q09 — Redundant Connection (LC 684)](04_union_find.ipynb) — **Medium**. DSU union succeeds only across distinct components. The edge closing the unique cycle is last cycle edge in input. [Concept](../concepts/05_union_find.ipynb).
- [Q11 — Network Delay Time (LC 743)](05_shortest_paths.ipynb) — **Medium**. Dijkstra pops the smallest tentative distance; nonnegative weights guarantee that a current minimum cannot be improved through a later vertex. Skip stale entries. [Concept](../concepts/06_shortest_paths.ipynb).
- [Q14 — Is Graph Bipartite? (LC 785)](06_mst_and_coloring.ipynb) — **Medium**. For every component, color an unseen root 0, assign neighbors opposite; same-color edge proves no valid assignment. [Concept](../concepts/07_mst_and_bipartite.ipynb).

## Stage B — 4 strengthening questions

- [Q03 — Clone Graph (LC 133)](01_traversal_and_components.ipynb) — **Medium**. Create a clone at first discovery; populate cloned neighbors using mapped identities. Never connect a clone to an original. [Concept](../concepts/02_bfs_dfs_traversal.ipynb).
- [Q05 — Surrounded Regions (LC 130)](02_grid_and_multisource.ipynb) — **Medium**. Multi-source traversal from boundary O cells marks precisely those that must remain; flip remaining O. [Concept](../concepts/03_grid_graph_problems.ipynb).
- [Q08 — Course Schedule II (LC 210)](03_topological_order.ipynb) — **Medium**. Kahn emits only vertices whose prerequisites have already been emitted; reject incomplete output. [Concept](../concepts/04_cycle_detection_and_topological_sort.ipynb).
- [Q10 — Satisfiability of Equality Equations (LC 990)](04_union_find.ipynb) — **Medium**. Union all equalities first; then any inequality within one component is impossible. [Concept](../concepts/05_union_find.ipynb).

## Stage C — 3 prerequisite-based applications

- [Q12 — Cheapest Flights Within K Stops (LC 787)](05_shortest_paths.ipynb) — **Medium**. Use a copy of previous distances in each relaxation round so a round adds at most one edge. Keep best cost over up to that many edges. [Concept](../concepts/06_shortest_paths.ipynb).
- [Q13 — Path With Minimum Effort (LC 1631)](05_shortest_paths.ipynb) — **Medium**. Dijkstra with minimax relaxation: candidate=max(current effort, edge difference). Extending a path never decreases effort, so a minimum popped state is final. [Concept](../concepts/06_shortest_paths.ipynb).
- [Q15 — Min Cost to Connect All Points (LC 1584)](06_mst_and_coloring.ipynb) — **Medium**. Dense Prim maintains each unchosen vertex's cheapest edge to chosen set; select minimum by scan. Cut property proves safe. [Concept](../concepts/07_mst_and_bipartite.ipynb).

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
