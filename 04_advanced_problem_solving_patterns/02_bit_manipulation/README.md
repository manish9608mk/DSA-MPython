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

## 2. Must-do — 5 questions

- [Q01 — Single Number (LC 136)](questions/01_xor_and_single_numbers.ipynb) — **Easy**. XOR every value; equal pairs cancel, leaving singleton.
- [Q02 — Missing Number (LC 268)](questions/01_xor_and_single_numbers.ipynb) — **Easy**. XOR all indices 0..n and all values; common terms cancel.
- [Q04 — Number of 1 Bits (LC 191)](questions/02_counting_and_masks.ipynb) — **Easy**. Repeatedly clear the lowest set bit until zero.
- [Q05 — Counting Bits (LC 338)](questions/02_counting_and_masks.ipynb) — **Easy**. dp[i]=dp[i>>1]+(i&1). Shift removes final binary digit.
- [Q08 — Power of Two (LC 231)](questions/03_fixed_width_and_flags.ipynb) — **Easy**. Positive n has one set bit iff n&(n-1)==0.

## 3. Strengthening — 6 questions

- [Q03 — Single Number III (LC 260)](questions/01_xor_and_single_numbers.ipynb) — **Medium**. Isolate a differing bit with x&-x, partition values, XOR each partition.
- [Q06 — Maximum Product of Word Lengths (LC 318)](questions/02_counting_and_masks.ipynb) — **Medium**. Encode each alphabet as a 26-bit mask. Disjoint iff AND=0.
- [Q09 — Reverse Bits (LC 190)](questions/03_fixed_width_and_flags.ipynb) — **Easy**. Read low bit, shift answer left, append bit; repeat 32 times.

- [Q10 — Single Number II (LC 137)](questions/04_fixed_width_arithmetic_and_ranges.ipynb) — **Medium**. Count each of 32 bit positions modulo3 and reconstruct signed result.
- [Q11 — Sum of Two Integers (LC 371)](questions/04_fixed_width_arithmetic_and_ranges.ipynb) — **Medium**. XOR computes sum without carry, AND shifted left computes carry.
- [Q12 — Bitwise AND of Numbers Range (LC 201)](questions/04_fixed_width_arithmetic_and_ranges.ipynb) — **Medium**. Find common binary prefix by shifting both endpoints right until equal, then restore zeros.

## 4. Advanced / prerequisites — 1 questions

- [Q07 — Gray Code (LC 89)](questions/02_counting_and_masks.ipynb) — **Medium**. Generate g(i)=i^(i>>1); adjacent binary counters change a suffix, XOR transform makes only one Gray bit change.

## 5. Mastery checklist

XOR cancels pairs; x & (x-1) clears lowest set bit for nonnegative x; x & -x isolates it. Power of two requires x>0. Mask operations use O(B) bit work for B-bit integers; fixed 32-bit tasks are constant bounded work. Mask subsets encode chosen indices, not values. Mask negative values before fixed-width popcount or shifts.

[Practice roadmap](questions/README.md) · [Revision](concepts/05_detailed_revision_cheatsheet.ipynb) · [Phase 04](../README.md) · [Study format](../../00_guide/dsa_study_format.md)
