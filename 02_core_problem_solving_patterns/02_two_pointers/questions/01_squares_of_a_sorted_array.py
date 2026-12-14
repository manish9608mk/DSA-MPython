"""
977. SQUARES OF A SORTED ARRAY
LeetCode: https://leetcode.com/problems/squares-of-a-sorted-array/
Difficulty: Easy

PROBLEM
Given an integer array nums sorted in non-decreasing order, return an array of the squares of each number, also sorted in non-decreasing order.

Example 1: nums = [-4,-1,0,3,10] -> [0,1,9,16,100]
Example 2: nums = [-7,-3,2,3,11] -> [4,9,9,49,121]
Constraints: 1 <= n <= 10^4, -10^4 <= nums[i] <= 10^4, nums is sorted. Follow-up: do it in O(n), not O(n log n).

PATTERN
Two Pointers (opposite ends) + fill the answer from the back

APPROACH 1 — SQUARE THEN SORT
Square every number and call sort on the result.
Time O(n log n), space O(n) for the output.

APPROACH 2 — SPLIT AT ZERO AND MERGE
Find where the numbers become non-negative. The squares of the negative part, read right to left, are increasing; the squares of the non-negative part, read left to right, are increasing. Merge the two sorted streams with two pointers that move away from the middle.
Time O(n), space O(n).

APPROACH 3 — TWO POINTERS FROM THE ENDS (OPTIMAL)
The largest square is always at one of the two ends (the most negative or the most positive number). Compare abs(nums[left]) and abs(nums[right]), write the bigger square at the END of the result, and move that pointer inward.
Time O(n), space O(n) for the output (O(1) extra).

DRY RUN
nums=[-4,-1,0,3,10]: |-4|=4 vs |10|=10 -> write 100 at the back, right moves left. Next |-4|=4 vs |3|=3 -> write 16, left moves right. Continue -> [0,1,9,16,100].

EDGE CASES
- All negative numbers: [-3,-2,-1] -> [1,4,9].
- All non-negative numbers: [1,2,3] -> [1,4,9].
- Single element, negative or positive.
- Duplicates and zero: [-2,0,0,2].

COMPLEXITY
Two pointers: O(n) time, O(n) output space (O(1) extra).

INTERVIEW EXPLANATION
"The array is sorted, so the biggest square is at one of the two ends. I keep a left and a right pointer, compare their absolute values, and place the larger square at the back of the answer, filling from right to left. Each element is used once, so it is O(n) time."

COMMON MISTAKES
- Filling the result from the front: the smallest square is in the middle, not at an end.
- Comparing nums[left] and nums[right] directly instead of their absolute values.
- Forgetting that the loop must run n times and not stop when the pointers cross early.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

Squaring turns a sorted array into a 'valley' shape: values fall while negative and rise once positive. The maximum of any remaining range is always at one of its two ends, so we can build the answer from the largest square to the smallest.


APPROACH ANALYSIS

APPROACH 1 — SQUARE THEN SORT
Square every number and call sort on the result.
Time O(n log n), space O(n) for the output.
Trade-off: Shortest code, but it ignores that the input is already sorted and so misses the O(n) follow-up.

APPROACH 2 — SPLIT AT ZERO AND MERGE
Find where the numbers become non-negative. The squares of the negative part, read right to left, are increasing; the squares of the non-negative part, read left to right, are increasing. Merge the two sorted streams with two pointers that move away from the middle.
Time O(n), space O(n).
Trade-off: Linear, but needs the extra step of finding the split point and has more cases to handle.

APPROACH 3 — TWO POINTERS FROM THE ENDS (OPTIMAL)
The largest square is always at one of the two ends (the most negative or the most positive number). Compare abs(nums[left]) and abs(nums[right]), write the bigger square at the END of the result, and move that pointer inward.
Time O(n), space O(n) for the output (O(1) extra).
Trade-off: Simplest linear solution. The trick is to fill the result from the back to the front.


WHY THE RECOMMENDED APPROACH WORKS

Invariant: nums[left..right] is the range of numbers whose squares are not yet placed. Its largest square is max(nums[left]^2, nums[right]^2) because the array is sorted, so the absolute value is largest at an end. We place it at position pos, which is the largest free slot of the answer, then shrink the range. By induction the answer is filled correctly from the back, and each number is placed exactly once.


STEP-BY-STEP THINKING

1. Notice that the input is sorted but squares of negatives reverse their order.
2. Ask where the largest square can be: only at the two ends.
3. So compare the two ends and take the bigger absolute value.
4. Because we always take the LARGEST, we write into the result from the last index to the first.
5. State the invariant: unplaced numbers are exactly nums[left..right].
6. Test all-negative, all-positive, and mixed arrays.


DRY RUN — DETAILED WALKTHROUGH

nums = [-4,-1,0,3,10], result = [0,0,0,0,0], left=0, right=4
pos=4: |-4|=4, |10|=10 -> right wins, result[4]=100, right=3
pos=3: |-4|=4, |3|=3 -> left wins, result[3]=16, left=1
pos=2: |-1|=1, |3|=3 -> right wins, result[2]=9, right=2
pos=1: |-1|=1, |0|=0 -> left wins, result[1]=1, left=2
pos=0: left=right=2, |0|=|0| -> right wins, result[0]=0
result = [0,1,9,16,100]


EDGE CASES TO TEST

- All negative numbers: [-3,-2,-1] -> [1,4,9].
- All non-negative numbers: [1,2,3] -> [1,4,9].
- Single element, negative or positive.
- Duplicates and zero: [-2,0,0,2].
- Equal absolute values at both ends: tie can go either way, result is the same.
- Large values: square up to 10^8 fits easily in Python.


COMMON INTERVIEW MISTAKES

1. Filling the result from the front: the smallest square is in the middle, not at an end.
2. Comparing nums[left] and nums[right] directly instead of their absolute values.
3. Forgetting that the loop must run n times and not stop when the pointers cross early.
4. Sorting after squaring and calling it O(n).


REUSABLE PATTERN TEMPLATE

result = [0] * n
left, right = 0, n - 1
for pos in range(n - 1, -1, -1):
    if abs(nums[left]) > abs(nums[right]):
        result[pos] = nums[left] ** 2
        left += 1
    else:
        result[pos] = nums[right] ** 2
        right -= 1


COMPLEXITY ANALYSIS

Sort method: O(n log n) time, O(n) space. Merge method: O(n) time, O(n) space. Two pointers from the ends: O(n) time, O(n) output space and O(1) additional space. Each pointer moves in one direction and the loop runs exactly n times.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"The array is sorted, so the biggest square is at one of the two ends. I keep a left and a right pointer, compare their absolute values, and place the larger square at the back of the answer, filling from right to left. Each element is used once, so it is O(n) time."


PATTERN MEMORY

Sorted input but a transformation breaks the order (squares, absolute values): the extremes are at the ends, so use opposite-end pointers and fill the answer from the back.


REVISION CHECKLIST

[ ] Explain why the largest square is at an end.
[ ] Fill the result from the back.
[ ] Compare absolute values, not raw values.
[ ] Test negative-only, positive-only and mixed input.
[ ] State O(n) time vs the O(n log n) sort.
[ ] Mention the split-at-zero merge as the alternative.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Two pointers from both ends, filling the answer from the back. It is O(n) and the easiest linear solution to code and to explain.

ADDITIONAL IMPLEMENTATION: The sort-based solution is the quick baseline; the split-at-zero merge is the same linear idea seen as 'merge two sorted lists'.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


def sorted_squares(nums: list[int]) -> list[int]:
    n = len(nums)
    result = [0] * n
    left, right = 0, n - 1
    for pos in range(n - 1, -1, -1):
        if abs(nums[left]) > abs(nums[right]):
            result[pos] = nums[left] * nums[left]
            left += 1
        else:
            result[pos] = nums[right] * nums[right]
            right -= 1
    return result


class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        return sorted_squares(nums)


def run_tests() -> None:
    assert sorted_squares([-4, -1, 0, 3, 10]) == [0, 1, 9, 16, 100]
    assert sorted_squares([-7, -3, 2, 3, 11]) == [4, 9, 9, 49, 121]
    assert sorted_squares([5]) == [25]
    assert sorted_squares([-5]) == [25]
    assert sorted_squares([-3, -2, -1]) == [1, 4, 9]
    assert sorted_squares([1, 2, 3]) == [1, 4, 9]
    assert sorted_squares([-2, 0, 0, 2]) == [0, 0, 4, 4]
    print("All Squares of a Sorted Array test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def sorted_squares_sort(nums: list[int]) -> list[int]:
    """O(n log n) time: square then sort."""
    return sorted(x * x for x in nums)


def sorted_squares_merge(nums: list[int]) -> list[int]:
    """O(n) time: merge the squares of the negative part and the non-negative part."""
    split = 0
    while split < len(nums) and nums[split] < 0:
        split += 1
    neg, pos = split - 1, split
    result = []
    while neg >= 0 and pos < len(nums):
        if nums[neg] * nums[neg] < nums[pos] * nums[pos]:
            result.append(nums[neg] * nums[neg])
            neg -= 1
        else:
            result.append(nums[pos] * nums[pos])
            pos += 1
    while neg >= 0:
        result.append(nums[neg] * nums[neg])
        neg -= 1
    while pos < len(nums):
        result.append(nums[pos] * nums[pos])
        pos += 1
    return result


def run_additional_tests() -> None:
    rng = random.Random(1)
    for _ in range(300):
        nums = sorted(rng.randint(-20, 20) for _ in range(rng.randint(1, 12)))
        expected = sorted_squares_sort(nums)
        assert sorted_squares(nums) == expected
        assert sorted_squares_merge(nums) == expected
    print("Sort, merge and two-pointer Squares of a Sorted Array approaches passed (300 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
