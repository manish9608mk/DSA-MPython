# Trie in Python — learning roadmap

**6 concept/revision notebooks · 3 practice notebooks · 9 question entries.**

Think of autocomplete in a dictionary. Every edge represents one character, and common prefixes share nodes. A terminal flag distinguishes a stored word from a mere prefix. Python dictionaries allocate children only when needed. A word of length L takes O(L) expected lookup/insert time and at most L new nodes. A wildcard can branch into many nodes.

## 1. Concept study order

- [00 beginner foundations](concepts/00_beginner_foundations.ipynb)
- [01 trie fundamentals](concepts/01_trie_fundamentals.ipynb)
- [02 trie problems](concepts/02_trie_problems.ipynb)
- [03 word search ii and xor trie](concepts/03_word_search_ii_and_xor_trie.ipynb)
- [04 trie patterns](concepts/04_trie_patterns.ipynb)
- [99 detailed revision cheatsheet](concepts/05_detailed_revision_cheatsheet.ipynb)

## 2. Must-do — 3 questions

- [Q01 — Implement Trie (LC 208)](questions/01_prefix_design.ipynb) — **Medium**. Walk one edge per character; mark exact word endings separately.
- [Q02 — Longest Common Prefix (LC 14)](questions/01_prefix_design.ipynb) — **Easy**. Advance while every word has the same character at current index.
- [Q03 — Replace Words (LC 648)](questions/01_prefix_design.ipynb) — **Medium**. Trie walk returns at earliest terminal node; this is shortest root.

## 3. Strengthening — 3 questions

- [Q04 — Design Add and Search Words Data Structure (LC 211)](questions/02_wildcards_and_xor.ipynb) — **Medium**. Trie DFS follows literal edge or branches over children on dot, accepting only terminal nodes at end.

- [Q07 — Search Suggestions System (LC 1268)](questions/03_prefix_search_and_counted_tries.ipynb) — **Medium**. Sort products once and use lower_bound for each prefix; inspect at most three following entries that start with prefix.
- [Q08 — Implement Trie II (LC 1804)](questions/03_prefix_search_and_counted_tries.ipynb) — **Medium**. Trie nodes hold pass count and end count.

## 4. Advanced / prerequisites — 3 questions

- [Q05 — Maximum XOR of Two Numbers in an Array (LC 421)](questions/02_wildcards_and_xor.ipynb) — **Medium**. Build binary trie, query each number preferring opposite bit from highest to lowest. Higher bit dominates all lower bits.

- [Q06 — Word Search II (LC 212)](questions/03_prefix_search_and_counted_tries.ipynb) — **Hard**. Insert words in trie; search board once from each cell, following only matching prefixes.
- [Q09 — Maximum XOR With an Element From Array (LC 1707)](questions/03_prefix_search_and_counted_tries.ipynb) — **Hard**. Sort values and queries by m; insert eligible numbers into binary trie as threshold rises.

## 5. Mastery checklist

Terminal markers, shared prefixes, wildcard branching, reverse tries, binary XOR tries and pruning. Count characters and visited nodes rather than merely words. Avoid creating missing nodes during read-only searches.

[Practice roadmap](questions/README.md) · [Revision](concepts/05_detailed_revision_cheatsheet.ipynb) · [Phase 04](../README.md) · [Study format](../../00_guide/dsa_study_format.md)
