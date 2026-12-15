# Queue & Deque — practice

[Concept roadmap](../README.md) · [Revision](../concepts/04_detailed_revision_cheatsheet.ipynb)

## Stage A — 6 must-do questions

- [Q01 — Implement Queue using Stacks (LC 232)](01_queue_design.ipynb) — Transfer input only when output empty; output top is oldest remaining item. [Concept](../concepts/01_queue_design_and_amortization.ipynb).
- [Q02 — Implement Stack using Queues (LC 225)](01_queue_design.ipynb) — Rotate older elements on each push so newest is at front. [Concept](../concepts/01_queue_design_and_amortization.ipynb).
- [Q03 — Design Circular Queue (LC 622)](01_queue_design.ipynb) — Use modular indices and size, insertion index (h+n)%k. [Concept](../concepts/01_queue_design_and_amortization.ipynb).
- [Q04 — Number of Recent Calls (LC 933)](02_fifo_simulation.ipynb) — Append time and evict strictly older front items. [Concept](../concepts/02_fifo_simulation_and_bfs.ipynb).
- [Q05 — Time Needed to Buy Tickets (LC 2073)](02_fifo_simulation.ipynb) — Persons i<=k contribute min(tickets[i],tickets[k]); later persons min(tickets[i],tickets[k]-1). [Concept](../concepts/02_fifo_simulation_and_bfs.ipynb).
- [Q06 — Rotting Oranges (LC 994)](03_bfs_frontiers.ipynb) — Multi-source BFS; enqueue all initial rotten cells, mark fresh when enqueued, track elapsed time. [Concept](../concepts/02_fifo_simulation_and_bfs.ipynb).

## Stage B — 4 strengthening questions

- [Q07 — 01 Matrix (LC 542)](03_bfs_frontiers.ipynb) — Multi-source BFS from all zeros assigns nearest distances by first discovery. [Concept](../concepts/02_fifo_simulation_and_bfs.ipynb).
- [Q08 — Sliding Window Maximum (LC 239)](04_monotonic_deque_applications.ipynb) — Expire front indices, remove dominated back indices, append current. [Concept](../concepts/03_monotonic_deque_and_window_extrema.ipynb).

### Additional practice

- [Q11 — Design Circular Deque (LC 641)](05_circular_deque_and_turn_simulation.ipynb) — **Medium**. Fixed ring array: head is index of first element and size tracks occupied slots. [Concept](../concepts/01_queue_design_and_amortization.ipynb).
- [Q12 — Dota2 Senate (LC 649)](05_circular_deque_and_turn_simulation.ipynb) — **Medium**. Two queues hold indices of active senators by party. [Concept](../concepts/01_queue_design_and_amortization.ipynb).

## Stage C — 2 prerequisite-based applications

- [Q09 — Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit (LC 1438)](04_monotonic_deque_applications.ipynb) — Maintain min and max deques; shrink while range too wide. [Concept](../concepts/03_monotonic_deque_and_window_extrema.ipynb).
- [Q10 — Jump Game VI (LC 1696)](04_monotonic_deque_applications.ipynb) — dp[i]=a[i]+max(dp[j]) for live predecessors. Maintain decreasing deque of DP scores, expire before computing next state. [Concept](../concepts/03_monotonic_deque_and_window_extrema.ipynb).

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
