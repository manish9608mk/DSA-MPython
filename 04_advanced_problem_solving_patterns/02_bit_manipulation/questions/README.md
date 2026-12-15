# Bit Manipulation — practice

[Concept roadmap](../README.md) · [Revision](../concepts/99_detailed_revision_cheatsheet.ipynb)

## Stage A — 5 must-do questions

- [Q01 — Single Number (LC 136)](01_xor_and_single_numbers.ipynb) — **Easy**. XOR every value; equal pairs cancel, leaving singleton. [Concept](../concepts/02_xor_and_single_number.ipynb).
- [Q02 — Missing Number (LC 268)](01_xor_and_single_numbers.ipynb) — **Easy**. XOR all indices 0..n and all values; common terms cancel. [Concept](../concepts/02_xor_and_single_number.ipynb).
- [Q04 — Number of 1 Bits (LC 191)](02_counting_and_masks.ipynb) — **Easy**. Repeatedly clear the lowest set bit until zero. [Concept](../concepts/03_counting_bits_and_bitmasks.ipynb).
- [Q05 — Counting Bits (LC 338)](02_counting_and_masks.ipynb) — **Easy**. dp[i]=dp[i>>1]+(i&1). Shift removes final binary digit. [Concept](../concepts/03_counting_bits_and_bitmasks.ipynb).
- [Q08 — Power of Two (LC 231)](03_fixed_width_and_flags.ipynb) — **Easy**. Positive n has one set bit iff n&(n-1)==0. [Concept](../concepts/01_bit_basics.ipynb).

## Stage B — 3 strengthening questions

- [Q03 — Single Number III (LC 260)](01_xor_and_single_numbers.ipynb) — **Medium**. Isolate a differing bit with x&-x, partition values, XOR each partition. [Concept](../concepts/02_xor_and_single_number.ipynb).
- [Q06 — Maximum Product of Word Lengths (LC 318)](02_counting_and_masks.ipynb) — **Medium**. Encode each alphabet as a 26-bit mask. Disjoint iff AND=0. [Concept](../concepts/03_counting_bits_and_bitmasks.ipynb).
- [Q09 — Reverse Bits (LC 190)](03_fixed_width_and_flags.ipynb) — **Easy**. Read low bit, shift answer left, append bit; repeat 32 times. [Concept](../concepts/01_bit_basics.ipynb).

## Stage C — 1 prerequisite-based applications

- [Q07 — Gray Code (LC 89)](02_counting_and_masks.ipynb) — **Medium**. Generate g(i)=i^(i>>1); adjacent binary counters change a suffix, XOR transform makes only one Gray bit change. [Concept](../concepts/03_counting_bits_and_bitmasks.ipynb).

[Study format](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
