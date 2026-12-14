"""
16. 3SUM CLOSEST
LeetCode: https://leetcode.com/problems/3sum-closest/
Difficulty: Medium

PROBLEM
Given an integer array nums of length n and an integer target, find three integers in nums such that the sum is closest to target. Return the sum of the three integers. You may assume that each input has exactly one solution.

Example 1: nums = [-1,2,1,-4], target = 1 -> 2 (-1 + 2 + 1 = 2)
Example 2: nums = [0,0,0], target = 1 -> 0
Constraints: 3 <= n <= 500, -1000 <= nums[i] <= 1000, -10^4 <= target <= 10^4.

PATTERN
Sort + fix one element + Two Pointers on the rest

APPROACH 1 — BRUTE FORCE
Check all triples (i, j, k) with i < j < k and keep the sum whose distance to the target is smallest.
Time O(n^3), space O(1).

APPROACH 2 — SORT + FIX TWO + BINARY SEARCH
Sort. For each pair (i, j) binary search the third number closest to target - nums[i] - nums[j] among the elements after j.
Time O(n^2 log n), space O(1).

APPROACH 3 — SORT + FIX ONE + TWO POINTERS (OPTIMAL)
Sort. For each i run left = i+1 and right = n-1. If the sum is below the target move left up; if above move right down; if equal return immediately. Track the sum with the smallest distance.
Time O(n^2), space O(1) (plus sort).

DRY RUN
[-1,2,1,-4] sorted [-4,-1,1,2], target 1: i=0 (-4): sums -4+-1+2=-3 (<1, left up) -> -4+1+2=-1 -> best so far -1. i=1 (-1): -1+1+2=2 -> distance 1, best=2. Answer 2.

EDGE CASES
- Exact match exists: return immediately.
- All numbers equal: [0,0,0].
- Target very large or very small (the answer is the three largest or smallest).
- Negative numbers and duplicates.

COMPLEXITY
O(n^2) time (n iterations of an O(n) two pointer scan) and O(1) extra space apart from the sort.

INTERVIEW EXPLANATION
"I sort the array, fix the first number, and use two pointers on the rest. If the three-number sum is smaller than the target I move the left pointer to increase it, if larger I move the right pointer to decrease it. At every step I keep the sum closest to the target and stop early on an exact match. It is O(n^2)."

COMMON MISTAKES
- Not sorting before using two pointers.
- Comparing sums with the target instead of comparing distances abs(sum - target).
- Moving the wrong pointer after the comparison.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

For a fixed first number, the best pair in the sorted rest can be found by a two pointer sweep, because moving left up increases the sum and moving right down decreases it, in small controlled steps.


APPROACH ANALYSIS

APPROACH 1 — BRUTE FORCE
Check all triples (i, j, k) with i < j < k and keep the sum whose distance to the target is smallest.
Time O(n^3), space O(1).
Trade-off: Correct, but 500^3 = 125 million is too slow in Python.

APPROACH 2 — SORT + FIX TWO + BINARY SEARCH
Sort. For each pair (i, j) binary search the third number closest to target - nums[i] - nums[j] among the elements after j.
Time O(n^2 log n), space O(1).
Trade-off: Simple idea but slower than the two pointer solution.

APPROACH 3 — SORT + FIX ONE + TWO POINTERS (OPTIMAL)
Sort. For each i run left = i+1 and right = n-1. If the sum is below the target move left up; if above move right down; if equal return immediately. Track the sum with the smallest distance.
Time O(n^2), space O(1) (plus sort).
Trade-off: Standard 3Sum technique with a closeness check instead of an equality check.


WHY THE RECOMMENDED APPROACH WORKS

Fix i and consider the pair (left, right). If the total is below the target, every pair (left', right) with left' <= left has a total at most as large, so it is at least as far below the target; those pairs cannot beat the current best, so left can move up safely. The symmetric argument handles a total above the target. Hence every candidate pair that could be closer is still reachable, and the sweep evaluates the closest total for this i.


STEP-BY-STEP THINKING

1. Recall 3Sum: sort, fix one, two pointers.
2. Replace 'total == 0' by 'distance to target is smaller than best'.
3. Update best at every step.
4. Move left or right according to total versus target.
5. Return early when total equals target.
6. Check against the brute force.


DRY RUN — DETAILED WALKTHROUGH

nums = [-1,2,1,-4], target = 1 -> sorted [-4,-1,1,2]
best = -4 + -1 + 1 = -4 (distance 5)
i=0 (-4): left=1, right=3: -4 + -1 + 2 = -3 -> distance 4 (better) best=-3; total < target -> left=2
          left=2, right=3: -4 + 1 + 2 = -1 -> distance 2 best=-1; total < target -> left=3 stop
i=1 (-1): left=2, right=3: -1 + 1 + 2 = 2 -> distance 1 best=2; total > target -> right=2 stop
answer = 2


EDGE CASES TO TEST

- Exact match exists: return immediately.
- All numbers equal: [0,0,0].
- Target very large or very small (the answer is the three largest or smallest).
- Negative numbers and duplicates.
- Exactly three numbers.


COMMON INTERVIEW MISTAKES

1. Not sorting before using two pointers.
2. Comparing sums with the target instead of comparing distances abs(sum - target).
3. Moving the wrong pointer after the comparison.
4. Skipping duplicates incorrectly (not required here, only an optimization).


REUSABLE PATTERN TEMPLATE

nums.sort()
best = nums[0] + nums[1] + nums[2]
for i in range(len(nums) - 2):
    left, right = i + 1, len(nums) - 1
    while left < right:
        total = nums[i] + nums[left] + nums[right]
        if abs(total - target) < abs(best - target):
            best = total
        if total == target:
            return total
        if total < target:
            left += 1
        else:
            right -= 1
return best


COMPLEXITY ANALYSIS

Brute force O(n^3). Fix two and binary search O(n^2 log n). Fix one and two pointers O(n^2). Space is O(1) except for the sort.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"I sort the array, fix the first number, and use two pointers on the rest. If the three-number sum is smaller than the target I move the left pointer to increase it, if larger I move the right pointer to decrease it. At every step I keep the sum closest to the target and stop early on an exact match. It is O(n^2)."


PATTERN MEMORY

Sum closest to a target with several numbers: sort, fix all but two, then close in with two pointers by comparing the sum with the target.


REVISION CHECKLIST

[ ] Sort first.
[ ] Compare distances, not sums.
[ ] Return early on an exact match.
[ ] Initialize best with the first three numbers.
[ ] State O(n^2).


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Sort + fix one + two pointers. It is the natural extension of 3Sum.

ADDITIONAL IMPLEMENTATION: Brute force and the binary search variant are implemented and compared by distance on random arrays.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


from itertools import combinations


def three_sum_closest(nums: list[int], target: int) -> int:
    nums = sorted(nums)
    best = nums[0] + nums[1] + nums[2]
    for i in range(len(nums) - 2):
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if abs(total - target) < abs(best - target):
                best = total
            if total == target:
                return total
            if total < target:
                left += 1
            else:
                right -= 1
    return best


class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        return three_sum_closest(nums, target)


def run_tests() -> None:
    assert three_sum_closest([-1, 2, 1, -4], 1) == 2
    assert three_sum_closest([0, 0, 0], 1) == 0
    assert three_sum_closest([1, 1, 1, 0], -100) == 2
    assert three_sum_closest([1, 1, -1, -1, 3], -1) == -1
    assert three_sum_closest([10, 20, 30, 40], 1000) == 90
    print("All 3Sum Closest test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def three_sum_closest_brute_force(nums: list[int], target: int) -> int:
    """O(n^3) time: try every triple."""
    return min((sum(t) for t in combinations(nums, 3)), key=lambda total: abs(total - target))


def three_sum_closest_binary_search(nums: list[int], target: int) -> int:
    """O(n^2 log n) time: fix two numbers and binary search the third."""
    nums = sorted(nums)
    n = len(nums)
    best = nums[0] + nums[1] + nums[2]
    for i in range(n - 2):
        for j in range(i + 1, n - 1):
            need = target - nums[i] - nums[j]
            k = bisect_left(nums, need, j + 1)
            for candidate in (k - 1, k):
                if j + 1 <= candidate < n:
                    total = nums[i] + nums[j] + nums[candidate]
                    if abs(total - target) < abs(best - target):
                        best = total
    return best


def run_additional_tests() -> None:
    rng = random.Random(13)
    for _ in range(300):
        nums = [rng.randint(-10, 10) for _ in range(rng.randint(3, 9))]
        target = rng.randint(-25, 25)
        expected = abs(three_sum_closest_brute_force(nums, target) - target)
        assert abs(three_sum_closest(nums, target) - target) == expected
        assert abs(three_sum_closest_binary_search(nums, target) - target) == expected
    print("Brute force, binary search and two-pointer 3Sum Closest approaches passed (300 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
