# DSA testing and verification standard

A correct explanation, passing samples and a successful notebook execution provide different evidence. Do not claim universal correctness from finite tests. Use the problem's exact constraints and output contract.

## Test design

| Category | Examples |
|---|---|
| Minimum legal input | Empty only if allowed, singleton, smallest graph, minimum k |
| Boundaries | Largest/smallest values, k endpoints, equality at interval boundaries |
| Structure | Duplicates, all equal, sorted/reverse, skewed trees, disconnected graphs |
| Signs and numeric values | Zero, negatives, large integers, modulo only when applicable |
| Failure/no answer | Unreachable target, missing key, impossible assignment where legal |
| Mutation | Copy input for independent runs; check whether original must be preserved |
| Multiple valid answers | Validate membership, objective, legality and uniqueness instead of arbitrary ordering |
| Regression | Preserve the smallest input exposing a previously fixed error |

## Differential testing example

This example compares two implementations of the same count-subarrays contract with deterministic fixtures and a seeded random generator. The brute force is O(n²); use small inputs only.

~~~python
from collections import defaultdict
from random import Random

def brute(nums, k):
    count = 0
    for l in range(len(nums)):
        total = 0
        for r in range(l, len(nums)):
            total += nums[r]
            count += total == k
    return count

def fast(nums, k):
    seen = defaultdict(int, {0: 1})
    total = ans = 0
    for x in nums:
        total += x
        ans += seen[total - k]
        seen[total] += 1
    return ans

cases = [([], 0, 0), ([0, 0], 0, 3),
         ([1, -1, 1], 1, 3), ([2, 2], 3, 0)]
for a, k, expected in cases:
    assert brute(a, k) == fast(a, k) == expected

rng = Random(42)
for _ in range(500):
    a = [rng.randint(-4, 4) for _ in range(rng.randrange(9))]
    k = rng.randint(-8, 8)
    assert fast(a, k) == brute(a, k), (a, k)
~~~

The empty list is allowed in this teaching contract; remove that case if a particular problem forbids it. Seeded random testing is reproducible but not exhaustive. A brute-force oracle itself needs independent known-answer tests. Use assertions without Python's -O flag; production validation should not rely on assert.

## Additional strategies

For enumeration compare normalized valid outputs only when order is unspecified. For sorting verify sorted order and multiset equality, and stability if promised. For graph paths verify edges, endpoint, cost and feasibility; compare with a small exhaustive or independent oracle when tractable. For data-structure design replay a sequence of operations against a simple reference model. For performance, separate correctness tests from bounded stress tests and measure time/memory under recorded conditions.

## Notebook verification

1. Use a fresh isolated environment with the required Python and dependencies.
2. Restart kernel and run all cells in order. Do not trust cached outputs or hidden state.
3. Run every implementation against its contract, including negative tests where appropriate.
4. Verify all relative links and Markdown formatting; inspect the diff.
5. Record commit, interpreter, command, number passed/failed/skipped and failures. If execution is unavailable, state “not executed” explicitly.
6. Do not modify unrelated chapters, rewrite unrelated output cells or expose secrets.

Example local command (requires Jupyter/nbconvert installed): `jupyter nbconvert --to notebook --execute path/to/notebook.ipynb --output /tmp/dsa-verified.ipynb`. Use a fresh output location, a suitable kernel and bounded timeout; execute only trusted notebooks in an appropriate environment. This command is an example, not a claim that it has been run here.

See [study format](dsa_study_format.md), [Python complexity reference](Python_Complexity_Reference.md) and [practice tracker](PRACTICE_TRACKER.md).
