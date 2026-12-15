# Design Problems — Python learning roadmap

**6 concept/revision notebooks · 5 practice notebooks · 16 questions.**

Study operation contracts, state invariants, caches, histories, iterators, aggregation and system-flavoured interview designs.

## 1. Concept study order

- [00 beginner foundations](concepts/00_beginner_foundations.ipynb)
- [01 design toolbox and basic designs](concepts/01_design_toolbox_and_basic_designs.ipynb)
- [02 lru lfu and ttl caches](concepts/02_lru_lfu_and_ttl_caches.ipynb)
- [03 iterators and data stream designs](concepts/03_iterators_and_data_stream_designs.ipynb)
- [04 rate limiters hashing ring and bloom filter](concepts/04_rate_limiters_hashing_ring_and_bloom_filter.ipynb)
- [99 detailed revision cheatsheet](concepts/99_detailed_revision_cheatsheet.ipynb)

## 2. Must-do — 7 questions

- [Q01 — Insert Delete GetRandom O(1) (LC 380)](questions/01_hashing_and_random_access.ipynb) — **Medium**. Maintain dense array and value→index map; deletion swaps last value into removed slot then pops. Uniform index gives uniform value.
- [Q02 — Time Based Key-Value Store (LC 981)](questions/01_hashing_and_random_access.ipynb) — **Medium**. Append sorted timestamps per key; binary search upper bound then take predecessor.
- [Q03 — Design HashMap (LC 706)](questions/01_hashing_and_random_access.ipynb) — **Easy**. Separate chaining: equal keys always map to same bucket, update existing key, resize when load factor exceeds threshold.
- [Q04 — LRU Cache (LC 146)](questions/02_cache_eviction.ipynb) — **Medium**. OrderedDict maintains the same recency invariant: move successful accesses and writes to end; evict first key.
- [Q07 — Peeking Iterator (LC 284)](questions/03_iterators_and_history.ipynb) — **Medium**. Use unique sentinel for exhaustion; peek returns buffer, next returns it and refills.
- [Q09 — Design Underground System (LC 1396)](questions/03_iterators_and_history.ipynb) — **Medium**. Active map stores check-in; completed route map stores total duration and count. Remove active entry on checkout.
- [Q10 — Logger Rate Limiter (LC 359)](questions/04_system_flavoured_design.ipynb) — **Easy**. For each message accept iff absent or t-last>=10; update only on acceptance.

## 3. Strengthening — 5 questions

- [Q06 — TTL cache — expiration and overwrite](questions/02_cache_eviction.ipynb) — **Guided**. Heap records (expiry,version,key); dictionary records current version. Ignore stale expirations from overwrites.
- [Q08 — Snapshot Array (LC 1146)](questions/03_iterators_and_history.ipynb) — **Medium**. Per-index sorted history of (snap ID,value); overwrite current unsnapped record and binary search predecessor for get.
- [Q11 — Sliding-window rate limiter](questions/04_system_flavoured_design.ipynb) — **Guided**. Deque expires timestamps <=t-W, then accept iff active count<k.

- [Q13 — Design Twitter (LC 355)](questions/05_ordered_streams_and_frequency_design.ipynb) — **Medium**. Maintain per-user tweet lists and follow sets.
- [Q14 — Flatten Nested List Iterator (LC 341)](questions/05_ordered_streams_and_frequency_design.ipynb) — **Medium**. Lazy iterator keeps stack of iterators over nested lists.

## 4. Advanced / prerequisites — 4 questions

- [Q05 — LFU Cache (LC 460)](questions/02_cache_eviction.ipynb) — **Hard**. Map keys to value/frequency, frequency to OrderedDict of recency, and track minimum live frequency. Promote by one on access; new key resets minimum to1.
- [Q12 — Bloom Filter — approximate membership](questions/04_system_flavoured_design.ipynb) — **Guided**. Set all k positions on insert; reject if any position is zero. Repeated insert is idempotent. Hashing must be stable across operations.

- [Q15 — Maximum Frequency Stack (LC 895)](questions/05_ordered_streams_and_frequency_design.ipynb) — **Hard**. Frequency buckets: group[f] stores values in order they reached frequency f, maxFreq tracks highest nonempty group.
- [Q16 — All O(1) Data Structure (LC 432)](questions/05_ordered_streams_and_frequency_design.ipynb) — **Hard**. Keep counts in sorted buckets, key→bucket map.

## 5. Mastery checklist

Specify APIs, choose state, prove invariants, explain per-operation cost and compare against a direct reference. Distinguish single-threaded interview code from distributed production requirements.

[Practice](questions/README.md) · [Revision](concepts/99_detailed_revision_cheatsheet.ipynb) · [Study standard](../../00_guide/dsa_study_format.md) · [Phase 05](../README.md)
