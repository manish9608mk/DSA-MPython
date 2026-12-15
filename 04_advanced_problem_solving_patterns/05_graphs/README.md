# Graphs in Python — DSA learning roadmap

**10 concept/revision notebooks · 10 practice notebooks · 27 question entries.**

Prerequisites: Arrays, Hashing, Stack, Queue, Heap and Binary Search. Learn representation, traversal, ordering, connectivity, weighted paths and spanning trees.

## 1. Concept study order

- [00 beginner foundations](concepts/00_beginner_foundations.ipynb)
- [01 graph fundamentals](concepts/01_graph_fundamentals.ipynb)
- [02 bfs dfs traversal](concepts/02_bfs_dfs_traversal.ipynb)
- [03 grid graph problems](concepts/03_grid_graph_problems.ipynb)
- [04 cycle detection and topological sort](concepts/04_cycle_detection_and_topological_sort.ipynb)
- [05 union find](concepts/05_union_find.ipynb)
- [06 shortest paths](concepts/06_shortest_paths.ipynb)
- [07 mst and bipartite](concepts/07_mst_and_bipartite.ipynb)
- [08 graph patterns](concepts/08_graph_patterns.ipynb)
- [99 detailed revision cheatsheet](concepts/09_detailed_revision_cheatsheet.ipynb)

## 2. Must-do — 9 questions

- [Q01 — Find if Path Exists in Graph (LC 1971)](questions/01_traversal_and_components.ipynb) — **Easy**. BFS marks on enqueue, explores each reachable vertex once, stops on target. Every discovered node has a path from s.
- [Q02 — Number of Provinces (LC 547)](questions/01_traversal_and_components.ipynb) — **Medium**. Each new traversal starts exactly one previously unseen component; scan matrix rows directly.
- [Q04 — Number of Islands (LC 200)](questions/02_grid_and_multisource.ipynb) — **Medium**. Start flood traversal for each unvisited land cell. Mark at insertion, so each land cell belongs to exactly one counted component.
- [Q06 — Rotting Oranges (LC 994)](questions/02_grid_and_multisource.ipynb) — **Medium**. All rotten cells start at time zero; enqueue each newly reached fresh cell once. The last discovery time is the answer unless fresh remain.
- [Q07 — Course Schedule (LC 207)](questions/03_topological_order.ipynb) — **Medium**. Kahn queue starts with indegree zero. Removing a completed course reduces dependents' indegrees. A residual graph with no zero-indegree node contains a cycle.
- [Q09 — Redundant Connection (LC 684)](questions/04_union_find.ipynb) — **Medium**. DSU union succeeds only across distinct components. The edge closing the unique cycle is last cycle edge in input.
- [Q11 — Network Delay Time (LC 743)](questions/05_shortest_paths.ipynb) — **Medium**. Dijkstra pops the smallest tentative distance; nonnegative weights guarantee that a current minimum cannot be improved through a later vertex. Skip stale entries.
- [Q14 — Is Graph Bipartite? (LC 785)](questions/06_mst_and_coloring.ipynb) — **Medium**. For every component, color an unseen root 0, assign neighbors opposite; same-color edge proves no valid assignment.

- [Q19 — Max Area of Island (LC 695)](questions/08_grid_search_and_reverse_reachability.ipynb) — **Medium**. Iterative flood fill marks cells when pushed, so no duplicate work.

## 3. Strengthening — 8 questions

- [Q03 — Clone Graph (LC 133)](questions/01_traversal_and_components.ipynb) — **Medium**. Create a clone at first discovery; populate cloned neighbors using mapped identities. Never connect a clone to an original.
- [Q05 — Surrounded Regions (LC 130)](questions/02_grid_and_multisource.ipynb) — **Medium**. Multi-source traversal from boundary O cells marks precisely those that must remain; flip remaining O.
- [Q08 — Course Schedule II (LC 210)](questions/03_topological_order.ipynb) — **Medium**. Kahn emits only vertices whose prerequisites have already been emitted; reject incomplete output.
- [Q10 — Satisfiability of Equality Equations (LC 990)](questions/04_union_find.ipynb) — **Medium**. Union all equalities first; then any inequality within one component is impossible.

- [Q16 — Graph Valid Tree (LC 261)](questions/07_connectivity_and_components.ipynb) — **Medium**. DSU rejects edges joining vertices already in the same component.
- [Q17 — Number of Connected Components in an Undirected Graph (LC 323)](questions/07_connectivity_and_components.ipynb) — **Medium**. DSU starts with n components; decrement only on a successful union.
- [Q18 — Reorder Routes to Make All Paths Lead to the City Zero (LC 1466)](questions/07_connectivity_and_components.ipynb) — **Medium**. Build adjacency with cost 1 for original direction and 0 for reverse direction.
- [Q21 — Shortest Path in Binary Matrix (LC 1091)](questions/08_grid_search_and_reverse_reachability.ipynb) — **Medium**. Mark visited on enqueue and return distance of target when popped.

## 4. Advanced / prerequisites — 10 questions

- [Q12 — Cheapest Flights Within K Stops (LC 787)](questions/05_shortest_paths.ipynb) — **Medium**. Use a copy of previous distances in each relaxation round so a round adds at most one edge. Keep best cost over up to that many edges.
- [Q13 — Path With Minimum Effort (LC 1631)](questions/05_shortest_paths.ipynb) — **Medium**. Dijkstra with minimax relaxation: candidate=max(current effort, edge difference). Extending a path never decreases effort, so a minimum popped state is final.
- [Q15 — Min Cost to Connect All Points (LC 1584)](questions/06_mst_and_coloring.ipynb) — **Medium**. Dense Prim maintains each unchosen vertex's cheapest edge to chosen set; select minimum by scan. Cut property proves safe.

- [Q20 — Pacific Atlantic Water Flow (LC 417)](questions/08_grid_search_and_reverse_reachability.ipynb) — **Medium**. Two multi-source BFS traversals.
- [Q22 — Shortest Path in a Grid with Obstacles Elimination (LC 1293)](questions/08_grid_search_and_reverse_reachability.ipynb) — **Hard**. Dominance pruning: in BFS order keep maximum remaining budget discovered at each cell.
- [Q23 — Word Ladder (LC 127)](questions/09_implicit_graphs_and_topological_constraints.ipynb) — **Hard**. Bidirectional BFS starts at both endpoints, expands smaller frontier and removes discovered words from unvisited set.
- [Q24 — Alien Dictionary (LC 269)](questions/09_implicit_graphs_and_topological_constraints.ipynb) — **Hard**. Kahn topological sorting: add unique directed edges, count indegrees, process zero-indegree letters.
- [Q25 — Swim in Rising Water (LC 778)](questions/10_weighted_paths_and_union_find.ipynb) — **Hard**. Minimax Dijkstra: dist[v] is smallest possible maximum along a path.
- [Q26 — Accounts Merge (LC 721)](questions/10_weighted_paths_and_union_find.ipynb) — **Medium**. Union accounts by email ownership; group all emails by root and sort.
- [Q27 — Evaluate Division (LC 399)](questions/10_weighted_paths_and_union_find.ipynb) — **Medium**. Weighted DSU stores weight[x]=x/parent[x].

## 5. Mastery checklist

Explain representation costs, traversal invariants, graph direction, cycle tests, DSU, shortest path restrictions and MST cut property. Compare against a tiny oracle and trace a disconnected example.

[Practice roadmap](questions/README.md) · [Revision](concepts/09_detailed_revision_cheatsheet.ipynb) · [Study format](../../00_guide/dsa_study_format.md) · [Phase 04](../README.md)
