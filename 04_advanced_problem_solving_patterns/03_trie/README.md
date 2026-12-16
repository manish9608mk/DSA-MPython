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

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 3 |
| Strengthening | 3 |
| Advanced / prerequisites | 3 |

## 3. Key concepts

Terminal markers, shared prefixes, wildcard branching, reverse tries, binary XOR tries and pruning. Count characters and visited nodes rather than merely words. Avoid creating missing nodes during read-only searches.

[Revision](concepts/05_detailed_revision_cheatsheet.ipynb) · [Phase 04](../README.md) · [Study format](../../00_guide/dsa_study_format.md)
