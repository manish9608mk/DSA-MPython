# Trie — practice

[Concept roadmap](../README.md) · [Revision](../concepts/05_detailed_revision_cheatsheet.ipynb)

## Stage A — 3 must-do questions

- [Q01 — Implement Trie (LC 208)](01_prefix_design.ipynb) — **Medium**. Walk one edge per character; mark exact word endings separately. [Concept](../concepts/01_trie_fundamentals.ipynb).
- [Q02 — Longest Common Prefix (LC 14)](01_prefix_design.ipynb) — **Easy**. Advance while every word has the same character at current index. [Concept](../concepts/01_trie_fundamentals.ipynb).
- [Q03 — Replace Words (LC 648)](01_prefix_design.ipynb) — **Medium**. Trie walk returns at earliest terminal node; this is shortest root. [Concept](../concepts/01_trie_fundamentals.ipynb).

## Stage B — 3 strengthening questions

- [Q04 — Design Add and Search Words Data Structure (LC 211)](02_wildcards_and_xor.ipynb) — **Medium**. Trie DFS follows literal edge or branches over children on dot, accepting only terminal nodes at end. [Concept](../concepts/02_trie_problems.ipynb).

### Additional practice

- [Q07 — Search Suggestions System (LC 1268)](03_prefix_search_and_counted_tries.ipynb) — **Medium**. Sort products once and use lower_bound for each prefix; inspect at most three following entries that start with prefix. [Concept](../concepts/03_word_search_ii_and_xor_trie.ipynb).
- [Q08 — Implement Trie II (LC 1804)](03_prefix_search_and_counted_tries.ipynb) — **Medium**. Trie nodes hold pass count and end count. [Concept](../concepts/03_word_search_ii_and_xor_trie.ipynb).

## Stage C — 3 prerequisite-based applications

- [Q05 — Maximum XOR of Two Numbers in an Array (LC 421)](02_wildcards_and_xor.ipynb) — **Medium**. Build binary trie, query each number preferring opposite bit from highest to lowest. Higher bit dominates all lower bits. [Concept](../concepts/02_trie_problems.ipynb).

### Additional practice

- [Q06 — Word Search II (LC 212)](03_prefix_search_and_counted_tries.ipynb) — **Hard**. Insert words in trie; search board once from each cell, following only matching prefixes. [Concept](../concepts/03_word_search_ii_and_xor_trie.ipynb).
- [Q09 — Maximum XOR With an Element From Array (LC 1707)](03_prefix_search_and_counted_tries.ipynb) — **Hard**. Sort values and queries by m; insert eligible numbers into binary trie as threshold rises. [Concept](../concepts/03_word_search_ii_and_xor_trie.ipynb).

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
