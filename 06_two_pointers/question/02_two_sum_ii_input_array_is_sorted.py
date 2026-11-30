"""
167. TWO SUM II - INPUT ARRAY IS SORTED
LeetCode: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
Difficulty: Medium

PROBLEM
Given a 1-indexed array numbers sorted in non-decreasing order, find two numbers that add up to target. Return their 1-based indices [index1, index2] with index1 < index2. Exactly one solution exists. You may not use the same element twice. Use only constant extra space.

Example 1: numbers = [2,7,11,15], target = 9 -> [1,2]
Example 2: numbers = [2,3,4], target = 6 -> [1,3]
Example 3: numbers = [-1,0], target = -1 -> [1,2]
Constraints: 2 <= n <= 3*10^4, -1000 <= numbers[i] <= 1000, numbers is sorted.

PATTERN
Two Pointers (opposite ends) on a sorted array

APPROACH 1 — BRUTE FORCE
Check every pair (i, j) with i < j and return the first pair whose sum equals the target.
Time O(n^2), space O(1).

APPROACH 2 — HASH MAP
For each number look up target - number among numbers seen so far (the classic Two Sum).
Time O(n), space O(n).

APPROACH 3 — BINARY SEARCH FOR THE COMPLEMENT
For each index i binary search the range i+1..n-1 for target - numbers[i].
Time O(n log n), space O(1).

APPROACH 4 — TWO POINTERS (OPTIMAL)
Start with left=0 and right=n-1. If the sum is too small, move left right to increase it; if too big, move right left to decrease it; if equal, return.
Time O(n), space O(1).

DRY RUN
[2,7,11,15], target 9: left=0,right=3 -> 2+15=17 > 9 so right=2; 2+11=13 > 9 so right=1; 2+7=9 -> return [1,2].

EDGE CASES
- The pair is at the two ends or at adjacent positions.
- Negative numbers and zero: [-1,0] with target -1.
- Duplicates: [3,3] with target 6 -> [1,2].
- Target smaller than all sums can still have a valid pair with negatives.

COMPLEXITY
Two pointers: O(n) time, O(1) space. Each step discards one element and the pointers never move back.

INTERVIEW EXPLANATION
"Because the array is sorted, I place one pointer at each end. If the sum is smaller than the target, the left number is too small to pair with any remaining right number, so I move left forward. If the sum is larger, the right number is too big, so I move right back. This takes O(n) time and O(1) space."

COMMON MISTAKES
- Returning 0-based indices instead of 1-based.
- Using a hash map and then claiming O(1) space.
- Moving both pointers on a mismatch instead of exactly one.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

In a sorted array, comparing the sum of the two ends with the target tells us which end can be thrown away for good. That makes a linear scan possible without extra memory.


APPROACH ANALYSIS

APPROACH 1 — BRUTE FORCE
Check every pair (i, j) with i < j and return the first pair whose sum equals the target.
Time O(n^2), space O(1).
Trade-off: Always correct but too slow for n = 30000, and it ignores that the array is sorted.

APPROACH 2 — HASH MAP
For each number look up target - number among numbers seen so far (the classic Two Sum).
Time O(n), space O(n).
Trade-off: Works but breaks the constant-space requirement and does not use sortedness.

APPROACH 3 — BINARY SEARCH FOR THE COMPLEMENT
For each index i binary search the range i+1..n-1 for target - numbers[i].
Time O(n log n), space O(1).
Trade-off: Constant space and simple, but slower than the two pointer solution.

APPROACH 4 — TWO POINTERS (OPTIMAL)
Start with left=0 and right=n-1. If the sum is too small, move left right to increase it; if too big, move right left to decrease it; if equal, return.
Time O(n), space O(1).
Trade-off: Best: linear time and constant space, using the sorted order.


WHY THE RECOMMENDED APPROACH WORKS

Suppose numbers[left] + numbers[right] < target. Any pair that uses numbers[left] with a partner at or before right gives an even smaller sum, so numbers[left] cannot be part of any answer inside the current range; advancing left is safe. The symmetric argument discards numbers[right] when the sum is too large. Every step removes one candidate, so the search ends after at most n-1 steps, and the unique answer cannot be discarded.


STEP-BY-STEP THINKING

1. Spot 'sorted' and 'constant space' in the statement.
2. Rule out the hash map because of the space limit.
3. Try one pointer at each end and compute the sum.
4. Decide which pointer to move from the comparison with the target.
5. Prove that the discarded element can never be in the answer.
6. Return indices + 1 and test the small cases.


DRY RUN — DETAILED WALKTHROUGH

numbers = [2,7,11,15], target = 9
left=0, right=3: 2 + 15 = 17 > 9 -> 15 is too big for every partner -> right=2
left=0, right=2: 2 + 11 = 13 > 9 -> right=1
left=0, right=1: 2 + 7 = 9 == 9 -> return [1, 2]


EDGE CASES TO TEST

- The pair is at the two ends or at adjacent positions.
- Negative numbers and zero: [-1,0] with target -1.
- Duplicates: [3,3] with target 6 -> [1,2].
- Target smaller than all sums can still have a valid pair with negatives.
- Answer must be 1-indexed and index1 < index2.


COMMON INTERVIEW MISTAKES

1. Returning 0-based indices instead of 1-based.
2. Using a hash map and then claiming O(1) space.
3. Moving both pointers on a mismatch instead of exactly one.
4. Using left <= right, which could use the same element twice.


REUSABLE PATTERN TEMPLATE

left, right = 0, len(numbers) - 1
while left < right:
    total = numbers[left] + numbers[right]
    if total == target:
        return [left + 1, right + 1]
    if total < target:
        left += 1
    else:
        right -= 1


COMPLEXITY ANALYSIS

Brute force O(n^2) time. Hash map O(n) time and O(n) space. Binary search O(n log n) time and O(1) space. Two pointers O(n) time and O(1) space: each pointer moves at most n times in one direction.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"Because the array is sorted, I place one pointer at each end. If the sum is smaller than the target, the left number is too small to pair with any remaining right number, so I move left forward. If the sum is larger, the right number is too big, so I move right back. This takes O(n) time and O(1) space."


PATTERN MEMORY

Sorted array + pair with a target sum = two pointers from both ends. Sum too small -> left up. Sum too big -> right down.


REVISION CHECKLIST

[ ] Explain why discarding an end is safe.
[ ] Use left < right.
[ ] Return 1-based indices.
[ ] Name the hash map and binary search alternatives.
[ ] State O(n) time and O(1) space.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Two pointers from both ends. It is the only approach that is both O(n) time and O(1) space.

ADDITIONAL IMPLEMENTATION: Brute force, hash map and binary search versions are included to compare trade-offs and to stress test the optimal solution.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


def two_sum(numbers: list[int], target: int) -> list[int]:
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1
    return []


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        return two_sum(numbers, target)


def run_tests() -> None:
    assert two_sum([2, 7, 11, 15], 9) == [1, 2]
    assert two_sum([2, 3, 4], 6) == [1, 3]
    assert two_sum([-1, 0], -1) == [1, 2]
    assert two_sum([3, 3], 6) == [1, 2]
    assert two_sum([-5, -3, 0, 2, 8], 5) == [2, 5]
    assert two_sum([1, 2], 100) == []
    print("All Two Sum II test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def two_sum_brute_force(numbers: list[int], target: int) -> list[int]:
    """O(n^2) time, O(1) space."""
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                return [i + 1, j + 1]
    return []


def two_sum_hash_map(numbers: list[int], target: int) -> list[int]:
    """O(n) time, O(n) space."""
    seen = {}
    for i, value in enumerate(numbers):
        if target - value in seen:
            return [seen[target - value] + 1, i + 1]
        seen[value] = i
    return []


def two_sum_binary_search(numbers: list[int], target: int) -> list[int]:
    """O(n log n) time, O(1) space."""
    for i in range(len(numbers) - 1):
        need = target - numbers[i]
        j = bisect_left(numbers, need, i + 1)
        if j < len(numbers) and numbers[j] == need:
            return [i + 1, j + 1]
    return []


def run_additional_tests() -> None:
    rng = random.Random(2)
    for _ in range(300):
        numbers = sorted(rng.randint(-15, 15) for _ in range(rng.randint(2, 12)))
        i, j = sorted(rng.sample(range(len(numbers)), 2))
        target = numbers[i] + numbers[j]
        for func in (two_sum, two_sum_brute_force, two_sum_hash_map, two_sum_binary_search):
            a, b = func(numbers, target)
            assert 1 <= a < b <= len(numbers) and numbers[a - 1] + numbers[b - 1] == target
    print("Brute force, hash map, binary search and two-pointer Two Sum II approaches passed (300 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
