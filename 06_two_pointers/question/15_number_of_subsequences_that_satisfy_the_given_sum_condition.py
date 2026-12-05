"""
1498. NUMBER OF SUBSEQUENCES THAT SATISFY THE GIVEN SUM CONDITION
LeetCode: https://leetcode.com/problems/number-of-subsequences-that-satisfy-the-given-sum-condition/
Difficulty: Medium

PROBLEM
You are given an array of integers nums and an integer target. Return the number of non-empty subsequences of nums such that the sum of the minimum and maximum element on it is less than or equal to target. Since the answer may be too large, return it modulo 10^9 + 7.

Example 1: nums = [3,5,6,7], target = 9 -> 4 ([3], [3,5], [3,5,6], [3,6])
Example 2: nums = [3,3,6,8], target = 10 -> 6
Example 3: nums = [2,3,3,4,6,7], target = 12 -> 61
Constraints: 1 <= n <= 10^5, 1 <= nums[i] <= 10^6, 1 <= target <= 10^6.

PATTERN
Sort + Two Pointers + powers of two (counting subsets in bulk)

APPROACH 1 — BRUTE FORCE OVER SUBSETS
Enumerate every non-empty subset with a bitmask, compute its minimum and maximum, and count it when min + max <= target.
Time O(2^n * n), space O(1).

APPROACH 2 — SORT + BINARY SEARCH FOR EACH MINIMUM
Subsequences do not depend on order, so sort. For each index left as the minimum, find the rightmost index right with nums[left] + nums[right] <= target using bisect. Any subset of nums[left+1..right] together with nums[left] works, which is 2^(right-left) subsequences.
Time O(n log n), space O(n) for the powers of two.

APPROACH 3 — SORT + TWO POINTERS (OPTIMAL)
Sort. Keep left and right. If nums[left] + nums[right] <= target, then nums[left] is the minimum and every subset of the elements between left and right (right - left elements) can be added: add 2^(right - left) and move left up. Otherwise move right down.
Time O(n log n), space O(n) for the precomputed powers.

DRY RUN
[3,5,6,7], target 9: left=0 (3), right=3 (7): 10 > 9 -> right=2. 3+6=9 <= 9 -> add 2^(2-0)=4, left=1. 5+6=11 > 9 -> right=1. left=1, right=1: 5+5=10 > 9 -> right=0 stop. Total 4.

EDGE CASES
- Single element: counts if 2 * x <= target (min and max are the same element).
- All elements larger than target / 2: answer 0.
- Large n: the answer needs the modulo and precomputed powers.
- Duplicates: subsequences are counted by index choices, so equal values count separately.

COMPLEXITY
O(n log n) for sorting plus O(n) for the two pointers; O(n) space for the powers of two.

INTERVIEW EXPLANATION
"The order of elements does not matter for min and max, so I sort. With two pointers left and right, if nums[left] + nums[right] <= target, then nums[left] can be the minimum and each of the right - left elements after it (up to and including right) can be freely included or left out, so I add 2^(right - left) and move left up. Otherwise I move right down. I precompute powers of two modulo 10^9 + 7."

COMMON MISTAKES
- Forgetting the modulo or computing 2^k with a slow loop each time.
- Using right - left + 1 instead of right - left in the exponent.
- Trying to keep the original order, which is unnecessary for min and max.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

Sorting makes the minimum the leftmost chosen element and the maximum the rightmost chosen element. For a fixed minimum at left and any right with a valid sum, the elements strictly after left up to right can each be freely included or excluded.


APPROACH ANALYSIS

APPROACH 1 — BRUTE FORCE OVER SUBSETS
Enumerate every non-empty subset with a bitmask, compute its minimum and maximum, and count it when min + max <= target.
Time O(2^n * n), space O(1).
Trade-off: Only for n up to about 20. It is used here to validate the fast solutions.

APPROACH 2 — SORT + BINARY SEARCH FOR EACH MINIMUM
Subsequences do not depend on order, so sort. For each index left as the minimum, find the rightmost index right with nums[left] + nums[right] <= target using bisect. Any subset of nums[left+1..right] together with nums[left] works, which is 2^(right-left) subsequences.
Time O(n log n), space O(n) for the powers of two.
Trade-off: Good and simple, but the two pointer version avoids the repeated binary searches.

APPROACH 3 — SORT + TWO POINTERS (OPTIMAL)
Sort. Keep left and right. If nums[left] + nums[right] <= target, then nums[left] is the minimum and every subset of the elements between left and right (right - left elements) can be added: add 2^(right - left) and move left up. Otherwise move right down.
Time O(n log n), space O(n) for the precomputed powers.
Trade-off: One pass after sorting. Precompute powers of two modulo 10^9 + 7 so each step is O(1).


WHY THE RECOMMENDED APPROACH WORKS

Fix the minimum element at sorted index left. Let right be the largest index with nums[left] + nums[right] <= target. Any subsequence whose minimum is nums[left] and whose other elements come only from the indices left+1..right has maximum at most nums[right], so min + max <= target. There are right - left such elements, and each is free to be in or out, which gives 2^(right - left) subsequences (the empty choice is the single element nums[left]). As left grows, the allowed right can only shrink, which is why one pointer pass is enough.


STEP-BY-STEP THINKING

1. Realize that only the minimum and maximum matter, so sort.
2. For a chosen minimum, find the farthest allowed maximum.
3. Count free choices between them as 2^(right - left).
4. Use two pointers: move left up when the pair is valid, right down otherwise.
5. Precompute the powers of two modulo 10^9 + 7.
6. Validate against the brute force on small arrays.


DRY RUN — DETAILED WALKTHROUGH

nums = [3,3,6,8], target = 10, sorted already, pow2 = [1,2,4,8,16]
left=0 (3), right=3 (8): 11 > 10 -> right=2
left=0 (3), right=2 (6): 9 <= 10 -> add 2^(2-0) = 4, left=1
left=1 (3), right=2 (6): 9 <= 10 -> add 2^(2-1) = 2, left=2
left=2 (6), right=2 (6): 12 > 10 -> right=1 -> left > right stop
total = 6


EDGE CASES TO TEST

- Single element: counts if 2 * x <= target (min and max are the same element).
- All elements larger than target / 2: answer 0.
- Large n: the answer needs the modulo and precomputed powers.
- Duplicates: subsequences are counted by index choices, so equal values count separately.
- target large enough for every subset: 2^n - 1.


COMMON INTERVIEW MISTAKES

1. Forgetting the modulo or computing 2^k with a slow loop each time.
2. Using right - left + 1 instead of right - left in the exponent.
3. Trying to keep the original order, which is unnecessary for min and max.
4. Not counting the single-element subsequence when 2 * x <= target.


REUSABLE PATTERN TEMPLATE

nums.sort()
pow2 = [1] * (len(nums) + 1)
for k in range(1, len(pow2)):
    pow2[k] = pow2[k - 1] * 2 % MOD
left, right, total = 0, len(nums) - 1, 0
while left <= right:
    if nums[left] + nums[right] <= target:
        total = (total + pow2[right - left]) % MOD
        left += 1
    else:
        right -= 1


COMPLEXITY ANALYSIS

Brute force O(2^n * n). Binary search per left O(n log n). Two pointers O(n) after the O(n log n) sort. The powers of two table is O(n) time and space.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"The order of elements does not matter for min and max, so I sort. With two pointers left and right, if nums[left] + nums[right] <= target, then nums[left] can be the minimum and each of the right - left elements after it (up to and including right) can be freely included or left out, so I add 2^(right - left) and move left up. Otherwise I move right down. I precompute powers of two modulo 10^9 + 7."


PATTERN MEMORY

Counting subsequences by min and max: sort, and for each minimum count the free choices of the elements between as a power of two. Precompute powers modulo 10^9 + 7.


REVISION CHECKLIST

[ ] Sort first.
[ ] Exponent is right - left.
[ ] Precompute powers of two.
[ ] Apply the modulo.
[ ] Explain why left only moves up.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Sort + two pointers + precomputed powers of two. It is O(n log n) and handles n = 10^5.

ADDITIONAL IMPLEMENTATION: A bitmask brute force and the binary search variant are included and compared on small random arrays.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


MOD = 10**9 + 7


def num_subseq(nums: list[int], target: int) -> int:
    nums = sorted(nums)
    n = len(nums)
    pow2 = [1] * (n + 1)
    for k in range(1, n + 1):
        pow2[k] = pow2[k - 1] * 2 % MOD
    left, right, total = 0, n - 1, 0
    while left <= right:
        if nums[left] + nums[right] <= target:
            total = (total + pow2[right - left]) % MOD
            left += 1
        else:
            right -= 1
    return total


class Solution:
    def numSubseq(self, nums: list[int], target: int) -> int:
        return num_subseq(nums, target)


def run_tests() -> None:
    assert num_subseq([3, 5, 6, 7], 9) == 4
    assert num_subseq([3, 3, 6, 8], 10) == 6
    assert num_subseq([2, 3, 3, 4, 6, 7], 12) == 61
    assert num_subseq([1], 2) == 1
    assert num_subseq([5], 5) == 0
    assert num_subseq([1, 1, 1], 2) == 7                      # every non-empty subset works
    assert num_subseq([1] * 100, 2) == (pow(2, 100, MOD) - 1) % MOD
    print("All Number of Subsequences That Satisfy the Given Sum Condition test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def num_subseq_brute_force(nums: list[int], target: int) -> int:
    """O(2^n * n) time: enumerate every non-empty subset with a bitmask."""
    n, count = len(nums), 0
    for mask in range(1, 1 << n):
        chosen = [nums[i] for i in range(n) if mask >> i & 1]
        if min(chosen) + max(chosen) <= target:
            count += 1
    return count % MOD


def num_subseq_binary_search(nums: list[int], target: int) -> int:
    """O(n log n) time: for each minimum find the farthest allowed maximum with bisect."""
    nums = sorted(nums)
    n = len(nums)
    pow2 = [1] * (n + 1)
    for k in range(1, n + 1):
        pow2[k] = pow2[k - 1] * 2 % MOD
    total = 0
    for left in range(n):
        right = bisect_right(nums, target - nums[left]) - 1
        if right < left:
            break                                          # no maximum for this or any larger minimum
        total = (total + pow2[right - left]) % MOD
    return total


def run_additional_tests() -> None:
    rng = random.Random(15)
    for _ in range(300):
        nums = [rng.randint(1, 10) for _ in range(rng.randint(1, 10))]
        target = rng.randint(2, 20)
        expected = num_subseq_brute_force(nums, target)
        assert num_subseq(nums, target) == expected
        assert num_subseq_binary_search(nums, target) == expected
    print("Brute force, binary search and two-pointer Number of Subsequences approaches passed (300 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
