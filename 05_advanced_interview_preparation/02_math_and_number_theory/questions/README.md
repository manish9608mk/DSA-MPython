# Math & Number Theory — practice checklist

[Concept roadmap](../README.md) · [Revision](../concepts/99_detailed_revision_cheatsheet.ipynb)

## Stage A — 6 must-do questions

- [Q01 — Greatest Common Divisor of Strings (LC 1071)](01_divisibility_and_primes.ipynb) — **Easy**. If a+b != b+a no common repeating word exists. Otherwise both are powers of one primitive word and prefix of gcd(lengths) is largest. [Concept](../concepts/01_gcd_primes_and_factors.ipynb).
- [Q02 — Count Primes (LC 204)](01_divisibility_and_primes.ipynb) — **Medium**. Sieve marks composite multiples starting p². Every composite below n has a prime divisor <=sqrt(composite). [Concept](../concepts/01_gcd_primes_and_factors.ipynb).
- [Q04 — Pow(x, n) (LC 50)](02_exponentiation_and_modular.ipynb) — **Medium**. Binary exponentiation; if n<0 invert base first. Accumulator times base^remaining preserves desired power, subject to rounding. [Concept](../concepts/02_modular_arithmetic_and_fast_power.ipynb).
- [Q07 — Pascal's Triangle (LC 118)](03_combinatorics.ipynb) — **Easy**. Pascal identity C(i,j)=C(i-1,j-1)+C(i-1,j); boundaries1. [Concept](../concepts/03_combinatorics_and_counting.ipynb).
- [Q10 — Majority Element (LC 169)](04_math_patterns.ipynb) — **Easy**. Cancel pairs of unequal values using candidate and balance. Removing such pairs cannot eliminate a strict majority. [Concept](../concepts/04_math_patterns_for_interviews.ipynb).
- [Q11 — Excel Sheet Column Title (LC 168)](04_math_patterns.ipynb) — **Easy**. Subtract 1 before divmod by26 to account for lack of zero digit; reverse collected letters. [Concept](../concepts/04_math_patterns_for_interviews.ipynb).

## Stage B — 6 strengthening questions

- [Q03 — Four Divisors (LC 1390)](01_divisibility_and_primes.ipynb) — **Medium**. Every divisor pairs with x//d; count square-root divisor once; stop if count exceeds4. [Concept](../concepts/01_gcd_primes_and_factors.ipynb).
- [Q06 — Modular inverse — extended Euclid](02_exponentiation_and_modular.ipynb) — **Guided**. Extended Euclid maintains Bezout coefficients, so gcd(a,m)=1 gives a*x+m*y=1. Reduce x modulo m. [Concept](../concepts/02_modular_arithmetic_and_fast_power.ipynb).
- [Q08 — Unique Binary Search Trees (LC 96)](03_combinatorics.ipynb) — **Medium**. For root k, left and right choices independent: C[n]=sum C[k]*C[n-1-k]. Closed form C(2n,n)/(n+1). [Concept](../concepts/03_combinatorics_and_counting.ipynb).
- [Q12 — Ugly Number II (LC 264)](04_math_patterns.ipynb) — **Medium**. Maintain three pointers to smallest unused multiples of2,3,5; append minimum and advance all matching pointers to avoid duplicates. [Concept](../concepts/04_math_patterns_for_interviews.ipynb).

### Additional practice

- [Q13 — Happy Number (LC 202)](05_number_cycles_slopes_and_factor_counts.ipynb) — **Easy**. Use Floyd cycle detection: advance slow by one digit-square transform and fast by two. [Concept](../concepts/04_math_patterns_for_interviews.ipynb).
- [Q15 — Factorial Trailing Zeroes (LC 172)](05_number_cycles_slopes_and_factor_counts.ipynb) — **Medium**. Sum floor(n/5)+floor(n/25)+floor(n/125)+... [Concept](../concepts/04_math_patterns_for_interviews.ipynb).

## Stage C — 3 prerequisite-based applications

- [Q05 — Super Pow (LC 372)](02_exponentiation_and_modular.ipynb) — **Medium**. If processed exponent E becomes 10E+d, new residue is old^10 * a^d mod1337. No primality or coprimality assumption required. [Concept](../concepts/02_modular_arithmetic_and_fast_power.ipynb).
- [Q09 — Nth Ugly Number III (LC 1201)](03_combinatorics.ipynb) — **Medium**. Inclusion-exclusion: count multiples by floor division, subtract pair intersections via lcm, add triple intersection. First x with count>=n. [Concept](../concepts/03_combinatorics_and_counting.ipynb).

### Additional practice

- [Q14 — Max Points on a Line (LC 149)](05_number_cycles_slopes_and_factor_counts.ipynb) — **Hard**. For every anchor, group other points by reduced direction (dy/g,dx/g), where g=gcd(abs(dx),abs(dy)). [Concept](../concepts/04_math_patterns_for_interviews.ipynb).

[Study standard](../../../00_guide/dsa_study_format.md) · [Back to chapter](../README.md)
