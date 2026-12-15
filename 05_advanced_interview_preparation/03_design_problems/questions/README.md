# Design Problems — practice checklist

[Concept roadmap](../README.md) · [Revision](../concepts/99_detailed_revision_cheatsheet.ipynb)

## Stage A — 7 must-do questions

- [Q01 — Insert Delete GetRandom O(1) (LC 380)](01_hashing_and_random_access.ipynb) — **Medium**. Maintain dense array and value→index map; deletion swaps last value into removed slot then pops. Uniform index gives uniform value. [Concept](../concepts/01_design_toolbox_and_basic_designs.ipynb).
- [Q02 — Time Based Key-Value Store (LC 981)](01_hashing_and_random_access.ipynb) — **Medium**. Append sorted timestamps per key; binary search upper bound then take predecessor. [Concept](../concepts/01_design_toolbox_and_basic_designs.ipynb).
- [Q03 — Design HashMap (LC 706)](01_hashing_and_random_access.ipynb) — **Easy**. Separate chaining: equal keys always map to same bucket, update existing key, resize when load factor exceeds threshold. [Concept](../concepts/01_design_toolbox_and_basic_designs.ipynb).
- [Q04 — LRU Cache (LC 146)](02_cache_eviction.ipynb) — **Medium**. OrderedDict maintains the same recency invariant: move successful accesses and writes to end; evict first key. [Concept](../concepts/02_lru_lfu_and_ttl_caches.ipynb).
- [Q07 — Peeking Iterator (LC 284)](03_iterators_and_history.ipynb) — **Medium**. Use unique sentinel for exhaustion; peek returns buffer, next returns it and refills. [Concept](../concepts/03_iterators_and_data_stream_designs.ipynb).
- [Q09 — Design Underground System (LC 1396)](03_iterators_and_history.ipynb) — **Medium**. Active map stores check-in; completed route map stores total duration and count. Remove active entry on checkout. [Concept](../concepts/03_iterators_and_data_stream_designs.ipynb).
- [Q10 — Logger Rate Limiter (LC 359)](04_system_flavoured_design.ipynb) — **Easy**. For each message accept iff absent or t-last>=10; update only on acceptance. [Concept](../concepts/04_rate_limiters_hashing_ring_and_bloom_filter.ipynb).

## Stage B — 5 strengthening questions

- [Q06 — TTL cache — expiration and overwrite](02_cache_eviction.ipynb) — **Guided**. Heap records (expiry,version,key); dictionary records current version. Ignore stale expirations from overwrites. [Concept](../concepts/02_lru_lfu_and_ttl_caches.ipynb).
- [Q08 — Snapshot Array (LC 1146)](03_iterators_and_history.ipynb) — **Medium**. Per-index sorted history of (snap ID,value); overwrite current unsnapped record and binary search predecessor for get. [Concept](../concepts/03_iterators_and_data_stream_designs.ipynb).
- [Q11 — Sliding-window rate limiter](04_system_flavoured_design.ipynb) — **Guided**. Deque expires timestamps <=t-W, then accept iff active count<k. [Concept](../concepts/04_rate_limiters_hashing_ring_and_bloom_filter.ipynb).

### Additional practice

- [Q13 — Design Twitter (LC 355)](05_ordered_streams_and_frequency_design.ipynb) — **Medium**. Maintain per-user tweet lists and follow sets. [Concept](../concepts/03_iterators_and_data_stream_designs.ipynb).
- [Q14 — Flatten Nested List Iterator (LC 341)](05_ordered_streams_and_frequency_design.ipynb) — **Medium**. Lazy iterator keeps stack of iterators over nested lists. [Concept](../concepts/03_iterators_and_data_stream_designs.ipynb).

## Stage C — 4 prerequisite-based applications

- [Q05 — LFU Cache (LC 460)](02_cache_eviction.ipynb) — **Hard**. Map keys to value/frequency, frequency to OrderedDict of recency, and track minimum live frequency. Promote by one on access; new key resets minimum to1. [Concept](../concepts/02_lru_lfu_and_ttl_caches.ipynb).
- [Q12 — Bloom Filter — approximate membership](04_system_flavoured_design.ipynb) — **Guided**. Set all k positions on insert; reject if any position is zero. Repeated insert is idempotent. Hashing must be stable across operations. [Concept](../concepts/04_rate_limiters_hashing_ring_and_bloom_filter.ipynb).

### Additional practice

- [Q15 — Maximum Frequency Stack (LC 895)](05_ordered_streams_and_frequency_design.ipynb) — **Hard**. Frequency buckets: group[f] stores values in order they reached frequency f, maxFreq tracks highest nonempty group. [Concept](../concepts/03_iterators_and_data_stream_designs.ipynb).
- [Q16 — All O(1) Data Structure (LC 432)](05_ordered_streams_and_frequency_design.ipynb) — **Hard**. Keep counts in sorted buckets, key→bucket map. [Concept](../concepts/03_iterators_and_data_stream_designs.ipynb).

[Study standard](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
