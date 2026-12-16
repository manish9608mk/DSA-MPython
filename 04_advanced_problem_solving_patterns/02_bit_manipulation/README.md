# Bit Manipulation in Python — DSA learning roadmap

**6 concept/revision notebooks · 4 practice notebooks · 12 question entries.**

An access-permission integer can store independent yes/no flags. Bit i has value 2^i; use OR to set, AND with complement to clear, XOR to toggle, and shift/AND to read. Python integers have arbitrary precision and negative integers behave as if sign-extended indefinitely. Fixed-width tasks require an explicit mask. Complexity depends on bit length: treating an integer operation as constant is a bounded-word assumption.

## 1. Concept study order

- [00 beginner foundations](concepts/00_beginner_foundations.ipynb)
- [01 bit basics](concepts/01_bit_basics.ipynb)
- [02 xor and single number](concepts/02_xor_and_single_number.ipynb)
- [03 counting bits and bitmasks](concepts/03_counting_bits_and_bitmasks.ipynb)
- [04 bit patterns](concepts/04_bit_patterns.ipynb)
- [99 detailed revision cheatsheet](concepts/05_detailed_revision_cheatsheet.ipynb)

## 2. Practice questions

[Open the complete question index](questions/README.md) for problem links, approach cues and related concepts.

| Practice group | Questions |
|---|---:|
| Must-do | 5 |
| Strengthening | 6 |
| Advanced / prerequisites | 1 |

## 3. Key concepts

XOR cancels pairs; x & (x-1) clears lowest set bit for nonnegative x; x & -x isolates it. Power of two requires x>0. Mask operations use O(B) bit work for B-bit integers; fixed 32-bit tasks are constant bounded work. Mask subsets encode chosen indices, not values. Mask negative values before fixed-width popcount or shifts.

[Revision](concepts/05_detailed_revision_cheatsheet.ipynb) · [Phase 04](../README.md) · [Study format](../../00_guide/dsa_study_format.md)
