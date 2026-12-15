# Trie — practice

[Concept roadmap](../README.md) · [Revision](../concepts/99_detailed_revision_cheatsheet.ipynb)

## Stage A — 3 must-do questions

- [Q01 — Implement Trie (LC 208)](01_prefix_design.ipynb) — **Medium**. Walk one edge per character; mark exact word endings separately. [Concept](../concepts/01_trie_fundamentals.ipynb).
- [Q02 — Longest Common Prefix (LC 14)](01_prefix_design.ipynb) — **Easy**. Advance while every word has the same character at current index. [Concept](../concepts/01_trie_fundamentals.ipynb).
- [Q03 — Replace Words (LC 648)](01_prefix_design.ipynb) — **Medium**. Trie walk returns at earliest terminal node; this is shortest root. [Concept](../concepts/01_trie_fundamentals.ipynb).

## Stage B — 1 strengthening questions

- [Q04 — Design Add and Search Words Data Structure (LC 211)](02_wildcards_and_xor.ipynb) — **Medium**. Trie DFS follows literal edge or branches over children on dot, accepting only terminal nodes at end. [Concept](../concepts/02_trie_problems.ipynb).

## Stage C — 1 prerequisite-based applications

- [Q05 — Maximum XOR of Two Numbers in an Array (LC 421)](02_wildcards_and_xor.ipynb) — **Medium**. Build binary trie, query each number preferring opposite bit from highest to lowest. Higher bit dominates all lower bits. [Concept](../concepts/02_trie_problems.ipynb).

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
