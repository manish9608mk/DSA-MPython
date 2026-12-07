"""
581. SHORTEST UNSORTED CONTINUOUS SUBARRAY
LeetCode: https://leetcode.com/problems/shortest-unsorted-continuous-subarray/
Difficulty: Medium

PROBLEM
Given an integer array nums, find one continuous subarray such that if you only sort this subarray in non-decreasing order, then the whole array becomes sorted in non-decreasing order. Return the shortest such subarray's length.

Example 1: nums = [2,6,4,8,10,9,15] -> 5 (sort [6,4,8,10,9])
Example 2: nums = [1,2,3,4] -> 0
Example 3: nums = [1] -> 0
Constraints: 1 <= n <= 10^4, -10^5 <= nums[i] <= 10^5. Follow-up: solve it in O(n) time.

PATTERN
Two passes with running max and running min (two pointer boundaries)

APPROACH 1 — SORT AND COMPARE
Copy and sort the array. The first index where the two arrays differ is the left boundary and the last index where they differ is the right boundary.
Time O(n log n), space O(n).

APPROACH 2 — MONOTONIC STACK
Scan left to right keeping a stack of increasing values; whenever the current value is smaller than the top, pop and record the smallest popped index as the left boundary. Do a symmetric right-to-left pass for the right boundary.
Time O(n), space O(n).

APPROACH 3 — RUNNING MAX AND RUNNING MIN (OPTIMAL)
Scan left to right with the maximum seen so far. Any element smaller than that maximum is out of place, so the last such index is the right boundary. Scan right to left with the minimum seen so far. Any element larger than that minimum is out of place, so the last such index (the smallest index) is the left boundary.
Time O(n), space O(1).

DRY RUN
[2,6,4,8,10,9,15]: forward pass with the running max: 4 < 6 sets right=2, then 9 < 10 sets right=5. Backward pass with the running min: 10 > 9 sets left=4, then 6 > 4 sets left=1. Length = 5 - 1 + 1 = 5.

EDGE CASES
- Already sorted: 0.
- Single element: 0.
- Reverse sorted: the whole array.
- Duplicates: [1,3,2,2,2] -> 4.

COMPLEXITY
O(n) time and O(1) space for the two pass solution.

INTERVIEW EXPLANATION
"Moving left to right with the largest value seen so far, any element smaller than that maximum cannot be in its final place, so the last such element marks the right end of the subarray. Moving right to left with the smallest value seen so far, any element larger than that minimum is out of place, so the last such element marks the left end. If neither exists the array is sorted. It is two passes, O(n) time and O(1) space."

COMMON MISTAKES
- Taking the first and last descent only: the unsorted part may extend further because of earlier large or later small values.
- Using strict comparisons incorrectly with duplicates.
- Initializing the boundaries so that a sorted array returns a negative or wrong length.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

An element is in a correct position if it is at least every element before it and at most every element after it. The unsorted subarray spans from the first element that is larger than something after it to the last element that is smaller than something before it.


APPROACH ANALYSIS

APPROACH 1 — SORT AND COMPARE
Copy and sort the array. The first index where the two arrays differ is the left boundary and the last index where they differ is the right boundary.
Time O(n log n), space O(n).
Trade-off: Very easy to explain; not linear.

APPROACH 2 — MONOTONIC STACK
Scan left to right keeping a stack of increasing values; whenever the current value is smaller than the top, pop and record the smallest popped index as the left boundary. Do a symmetric right-to-left pass for the right boundary.
Time O(n), space O(n).
Trade-off: Linear but needs a stack.

APPROACH 3 — RUNNING MAX AND RUNNING MIN (OPTIMAL)
Scan left to right with the maximum seen so far. Any element smaller than that maximum is out of place, so the last such index is the right boundary. Scan right to left with the minimum seen so far. Any element larger than that minimum is out of place, so the last such index (the smallest index) is the left boundary.
Time O(n), space O(1).
Trade-off: Answers the follow-up with two simple passes.


WHY THE RECOMMENDED APPROACH WORKS

In the forward pass, nums[i] < max(nums[0..i-1]) means some earlier element is larger, so nums[i] must move left of that element and the subarray must include i. The last such i is the right end, since after it every element is at least the running maximum, so those elements are already in place relative to the prefix. The backward pass is symmetric. Everything outside [left, right] is at least its prefix maximum and at most its suffix minimum, so after sorting the inside the whole array is sorted.


STEP-BY-STEP THINKING

1. Define when an element is in its correct position.
2. Scan from the left tracking the maximum; mark the last element below it as the right end.
3. Scan from the right tracking the minimum; mark the last element above it as the left end.
4. If no right end was marked, return 0.
5. Otherwise return right - left + 1.
6. Check against the sort-and-compare solution.


DRY RUN — DETAILED WALKTHROUGH

nums = [1,3,2,2,2]
Forward (max): i=0 max=1; i=1 3>=1 max=3; i=2 2<3 right=2; i=3 2<3 right=3; i=4 2<3 right=4
Backward (min): i=4 min=2; i=3 2<=2 ok; i=2 2<=2 ok; i=1 3>2 left=1; i=0 1<=2 min=1
right=4, left=1 -> length 4
Sorting [3,2,2,2] gives [2,2,2,3] and the whole array becomes [1,2,2,2,3] which is sorted.


EDGE CASES TO TEST

- Already sorted: 0.
- Single element: 0.
- Reverse sorted: the whole array.
- Duplicates: [1,3,2,2,2] -> 4.
- Only the first or last element is out of place.
- Equal values next to the unsorted part must be included only if they are out of position.


COMMON INTERVIEW MISTAKES

1. Taking the first and last descent only: the unsorted part may extend further because of earlier large or later small values.
2. Using strict comparisons incorrectly with duplicates.
3. Initializing the boundaries so that a sorted array returns a negative or wrong length.
4. Sorting the array and calling it linear.


REUSABLE PATTERN TEMPLATE

right = left = -1
max_seen = float('-inf')
for i in range(n):
    if nums[i] >= max_seen:
        max_seen = nums[i]
    else:
        right = i
min_seen = float('inf')
for i in range(n - 1, -1, -1):
    if nums[i] <= min_seen:
        min_seen = nums[i]
    else:
        left = i
return 0 if right == -1 else right - left + 1


COMPLEXITY ANALYSIS

Sort and compare O(n log n) time and O(n) space. Monotonic stack O(n) time and O(n) space. Two pass running max/min O(n) time and O(1) space.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"Moving left to right with the largest value seen so far, any element smaller than that maximum cannot be in its final place, so the last such element marks the right end of the subarray. Moving right to left with the smallest value seen so far, any element larger than that minimum is out of place, so the last such element marks the left end. If neither exists the array is sorted. It is two passes, O(n) time and O(1) space."


PATTERN MEMORY

The minimal range to sort: the last index that is below the running maximum from the left and the first index that is above the running minimum from the right.


REVISION CHECKLIST

[ ] Forward pass with the max.
[ ] Backward pass with the min.
[ ] Return 0 for sorted input.
[ ] Handle duplicates with >= and <=.
[ ] Compare with sort-and-compare.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Two passes with running max and min. It is linear with constant space and short code.

ADDITIONAL IMPLEMENTATION: The sort-and-compare solution and the monotonic stack solution are implemented and cross-checked on random arrays.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


def find_unsorted_subarray(nums: list[int]) -> int:
    n = len(nums)
    right = left = -1
    max_seen = float("-inf")
    for i in range(n):
        if nums[i] >= max_seen:
            max_seen = nums[i]
        else:
            right = i
    min_seen = float("inf")
    for i in range(n - 1, -1, -1):
        if nums[i] <= min_seen:
            min_seen = nums[i]
        else:
            left = i
    return 0 if right == -1 else right - left + 1


class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:
        return find_unsorted_subarray(nums)


def run_tests() -> None:
    assert find_unsorted_subarray([2, 6, 4, 8, 10, 9, 15]) == 5
    assert find_unsorted_subarray([1, 2, 3, 4]) == 0
    assert find_unsorted_subarray([1]) == 0
    assert find_unsorted_subarray([2, 1]) == 2
    assert find_unsorted_subarray([1, 3, 2, 2, 2]) == 4
    assert find_unsorted_subarray([1, 2, 3, 3, 3]) == 0
    assert find_unsorted_subarray([1, 3, 2, 4, 5]) == 2
    assert find_unsorted_subarray([5, 4, 3, 2, 1]) == 5
    print("All Shortest Unsorted Continuous Subarray test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def find_unsorted_subarray_sort(nums: list[int]) -> int:
    """O(n log n) time: compare with the sorted copy."""
    expected = sorted(nums)
    diff = [i for i in range(len(nums)) if nums[i] != expected[i]]
    return diff[-1] - diff[0] + 1 if diff else 0


def find_unsorted_subarray_stack(nums: list[int]) -> int:
    """O(n) time and O(n) space: monotonic stacks from both directions."""
    n = len(nums)
    stack, left = [], n
    for i in range(n):
        while stack and nums[stack[-1]] > nums[i]:
            left = min(left, stack.pop())
        stack.append(i)
    stack, right = [], -1
    for i in range(n - 1, -1, -1):
        while stack and nums[stack[-1]] < nums[i]:
            right = max(right, stack.pop())
        stack.append(i)
    return 0 if right - left <= 0 else right - left + 1


def run_additional_tests() -> None:
    rng = random.Random(17)
    for _ in range(500):
        nums = [rng.randint(0, 6) for _ in range(rng.randint(1, 11))]
        expected = find_unsorted_subarray_sort(nums)
        assert find_unsorted_subarray(nums) == expected
        assert find_unsorted_subarray_stack(nums) == expected
    print("Sort, stack and running max/min Shortest Unsorted Continuous Subarray approaches passed (500 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
