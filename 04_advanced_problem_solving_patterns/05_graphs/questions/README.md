# Graphs — practice

[Concept roadmap](../README.md) · [Revision](../concepts/09_detailed_revision_cheatsheet.ipynb)

## Stage A — 9 must-do questions

- [Q01 — Find if Path Exists in Graph (LC 1971)](01_traversal_and_components.ipynb) — **Easy**. BFS marks on enqueue, explores each reachable vertex once, stops on target. Every discovered node has a path from s. [Concept](../concepts/02_bfs_dfs_traversal.ipynb).
- [Q02 — Number of Provinces (LC 547)](01_traversal_and_components.ipynb) — **Medium**. Each new traversal starts exactly one previously unseen component; scan matrix rows directly. [Concept](../concepts/02_bfs_dfs_traversal.ipynb).
- [Q04 — Number of Islands (LC 200)](02_grid_and_multisource.ipynb) — **Medium**. Start flood traversal for each unvisited land cell. Mark at insertion, so each land cell belongs to exactly one counted component. [Concept](../concepts/03_grid_graph_problems.ipynb).
- [Q06 — Rotting Oranges (LC 994)](02_grid_and_multisource.ipynb) — **Medium**. All rotten cells start at time zero; enqueue each newly reached fresh cell once. The last discovery time is the answer unless fresh remain. [Concept](../concepts/03_grid_graph_problems.ipynb).
- [Q07 — Course Schedule (LC 207)](03_topological_order.ipynb) — **Medium**. Kahn queue starts with indegree zero. Removing a completed course reduces dependents' indegrees. A residual graph with no zero-indegree node contains a cycle. [Concept](../concepts/04_cycle_detection_and_topological_sort.ipynb).
- [Q09 — Redundant Connection (LC 684)](04_union_find.ipynb) — **Medium**. DSU union succeeds only across distinct components. The edge closing the unique cycle is last cycle edge in input. [Concept](../concepts/05_union_find.ipynb).
- [Q11 — Network Delay Time (LC 743)](05_shortest_paths.ipynb) — **Medium**. Dijkstra pops the smallest tentative distance; nonnegative weights guarantee that a current minimum cannot be improved through a later vertex. Skip stale entries. [Concept](../concepts/06_shortest_paths.ipynb).
- [Q14 — Is Graph Bipartite? (LC 785)](06_mst_and_coloring.ipynb) — **Medium**. For every component, color an unseen root 0, assign neighbors opposite; same-color edge proves no valid assignment. [Concept](../concepts/07_mst_and_bipartite.ipynb).

### Additional practice

- [Q19 — Max Area of Island (LC 695)](08_grid_search_and_reverse_reachability.ipynb) — **Medium**. Iterative flood fill marks cells when pushed, so no duplicate work. [Concept](../concepts/03_grid_graph_problems.ipynb).

## Stage B — 8 strengthening questions

- [Q03 — Clone Graph (LC 133)](01_traversal_and_components.ipynb) — **Medium**. Create a clone at first discovery; populate cloned neighbors using mapped identities. Never connect a clone to an original. [Concept](../concepts/02_bfs_dfs_traversal.ipynb).
- [Q05 — Surrounded Regions (LC 130)](02_grid_and_multisource.ipynb) — **Medium**. Multi-source traversal from boundary O cells marks precisely those that must remain; flip remaining O. [Concept](../concepts/03_grid_graph_problems.ipynb).
- [Q08 — Course Schedule II (LC 210)](03_topological_order.ipynb) — **Medium**. Kahn emits only vertices whose prerequisites have already been emitted; reject incomplete output. [Concept](../concepts/04_cycle_detection_and_topological_sort.ipynb).
- [Q10 — Satisfiability of Equality Equations (LC 990)](04_union_find.ipynb) — **Medium**. Union all equalities first; then any inequality within one component is impossible. [Concept](../concepts/05_union_find.ipynb).

### Additional practice

- [Q16 — Graph Valid Tree (LC 261)](07_connectivity_and_components.ipynb) — **Medium**. DSU rejects edges joining vertices already in the same component. [Concept](../concepts/02_bfs_dfs_traversal.ipynb).
- [Q17 — Number of Connected Components in an Undirected Graph (LC 323)](07_connectivity_and_components.ipynb) — **Medium**. DSU starts with n components; decrement only on a successful union. [Concept](../concepts/02_bfs_dfs_traversal.ipynb).
- [Q18 — Reorder Routes to Make All Paths Lead to the City Zero (LC 1466)](07_connectivity_and_components.ipynb) — **Medium**. Build adjacency with cost 1 for original direction and 0 for reverse direction. [Concept](../concepts/02_bfs_dfs_traversal.ipynb).
- [Q21 — Shortest Path in Binary Matrix (LC 1091)](08_grid_search_and_reverse_reachability.ipynb) — **Medium**. Mark visited on enqueue and return distance of target when popped. [Concept](../concepts/03_grid_graph_problems.ipynb).

## Stage C — 10 prerequisite-based applications

- [Q12 — Cheapest Flights Within K Stops (LC 787)](05_shortest_paths.ipynb) — **Medium**. Use a copy of previous distances in each relaxation round so a round adds at most one edge. Keep best cost over up to that many edges. [Concept](../concepts/06_shortest_paths.ipynb).
- [Q13 — Path With Minimum Effort (LC 1631)](05_shortest_paths.ipynb) — **Medium**. Dijkstra with minimax relaxation: candidate=max(current effort, edge difference). Extending a path never decreases effort, so a minimum popped state is final. [Concept](../concepts/06_shortest_paths.ipynb).
- [Q15 — Min Cost to Connect All Points (LC 1584)](06_mst_and_coloring.ipynb) — **Medium**. Dense Prim maintains each unchosen vertex's cheapest edge to chosen set; select minimum by scan. Cut property proves safe. [Concept](../concepts/07_mst_and_bipartite.ipynb).

### Additional practice

- [Q20 — Pacific Atlantic Water Flow (LC 417)](08_grid_search_and_reverse_reachability.ipynb) — **Medium**. Two multi-source BFS traversals. [Concept](../concepts/03_grid_graph_problems.ipynb).
- [Q22 — Shortest Path in a Grid with Obstacles Elimination (LC 1293)](08_grid_search_and_reverse_reachability.ipynb) — **Hard**. Dominance pruning: in BFS order keep maximum remaining budget discovered at each cell. [Concept](../concepts/03_grid_graph_problems.ipynb).
- [Q23 — Word Ladder (LC 127)](09_implicit_graphs_and_topological_constraints.ipynb) — **Hard**. Bidirectional BFS starts at both endpoints, expands smaller frontier and removes discovered words from unvisited set. [Concept](../concepts/04_cycle_detection_and_topological_sort.ipynb).
- [Q24 — Alien Dictionary (LC 269)](09_implicit_graphs_and_topological_constraints.ipynb) — **Hard**. Kahn topological sorting: add unique directed edges, count indegrees, process zero-indegree letters. [Concept](../concepts/04_cycle_detection_and_topological_sort.ipynb).
- [Q25 — Swim in Rising Water (LC 778)](10_weighted_paths_and_union_find.ipynb) — **Hard**. Minimax Dijkstra: dist[v] is smallest possible maximum along a path. [Concept](../concepts/06_shortest_paths.ipynb).
- [Q26 — Accounts Merge (LC 721)](10_weighted_paths_and_union_find.ipynb) — **Medium**. Union accounts by email ownership; group all emails by root and sort. [Concept](../concepts/06_shortest_paths.ipynb).
- [Q27 — Evaluate Division (LC 399)](10_weighted_paths_and_union_find.ipynb) — **Medium**. Weighted DSU stores weight[x]=x/parent[x]. [Concept](../concepts/06_shortest_paths.ipynb).

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
