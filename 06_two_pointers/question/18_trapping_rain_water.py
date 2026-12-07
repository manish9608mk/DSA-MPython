"""
42. TRAPPING RAIN WATER
LeetCode: https://leetcode.com/problems/trapping-rain-water/
Difficulty: Hard

PROBLEM
Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.

Example 1: height = [0,1,0,2,1,0,1,3,2,1,2,1] -> 6
Example 2: height = [4,2,0,3,2,5] -> 9
Constraints: n == height.length, 1 <= n <= 2 * 10^4, 0 <= height[i] <= 10^5.

PATTERN
Two Pointers (opposite ends) with running left max and right max

APPROACH 1 — BRUTE FORCE PER BAR
For every bar find the tallest bar on its left and on its right. The water above this bar is min(left max, right max) - height, if positive. Sum over all bars.
Time O(n^2), space O(1).

APPROACH 2 — PREFIX AND SUFFIX MAX ARRAYS
Precompute left_max[i] and right_max[i] in two passes, then compute the water above each bar in a third pass.
Time O(n), space O(n).

APPROACH 3 — MONOTONIC STACK
Keep a stack of bar indices with decreasing heights. When a taller bar arrives, pop the bottom of a valley, compute the width between the new bar and the new top, and add the water layer: width * (min(top, current) - bottom).
Time O(n), space O(n).

APPROACH 4 — TWO POINTERS (OPTIMAL)
Keep left and right pointers with left_max and right_max. Always process the side with the smaller current bar: its water level is decided by its own side maximum, because the other side already has a taller wall.
Time O(n), space O(1).

DRY RUN
[4,2,0,3,2,5]: left=0 (4), right=5 (5): 4 < 5 so process left: left_max=4, water += 0, left=1. 2 < 5: water += 4-2=2; 0: += 4; 3: += 1; 2: += 2; total = 9.

EDGE CASES
- Fewer than 3 bars: 0.
- Strictly increasing or decreasing: 0.
- A single deep valley between two tall bars.
- Plateaus (equal heights).

COMPLEXITY
Two pointers: O(n) time and O(1) space. Arrays and stack: O(n) time and O(n) space. Brute force: O(n^2).

INTERVIEW EXPLANATION
"The water above a bar is min(tallest bar to its left, tallest bar to its right) minus its own height. With two pointers I keep left_max and right_max and always move the pointer that stands on the smaller bar: since the other side has a bar at least as tall, the smaller side's water level is determined only by its own maximum. I add left_max - height at each step. One pass, O(n) time, O(1) space."

COMMON MISTAKES
- Forgetting that water cannot be negative (use max with 0, or only add when below the max).
- Using the current bar instead of the running maximum on the other side.
- Moving the pointer at the taller bar.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

Water above a bar is limited by the shorter of the two tallest walls on its left and right. If the left wall is already known to be shorter than something on the right, the right side no longer matters for the bars on the left.


APPROACH ANALYSIS

APPROACH 1 — BRUTE FORCE PER BAR
For every bar find the tallest bar on its left and on its right. The water above this bar is min(left max, right max) - height, if positive. Sum over all bars.
Time O(n^2), space O(1).
Trade-off: Clearly correct and the best way to understand the formula.

APPROACH 2 — PREFIX AND SUFFIX MAX ARRAYS
Precompute left_max[i] and right_max[i] in two passes, then compute the water above each bar in a third pass.
Time O(n), space O(n).
Trade-off: Linear and easy to explain. Interviewers often ask to remove the two arrays.

APPROACH 3 — MONOTONIC STACK
Keep a stack of bar indices with decreasing heights. When a taller bar arrives, pop the bottom of a valley, compute the width between the new bar and the new top, and add the water layer: width * (min(top, current) - bottom).
Time O(n), space O(n).
Trade-off: Computes water layer by layer instead of bar by bar. A good alternative to know.

APPROACH 4 — TWO POINTERS (OPTIMAL)
Keep left and right pointers with left_max and right_max. Always process the side with the smaller current bar: its water level is decided by its own side maximum, because the other side already has a taller wall.
Time O(n), space O(1).
Trade-off: Best solution: one pass with constant space.


WHY THE RECOMMENDED APPROACH WORKS

Suppose height[left] < height[right]. The right maximum is at least height[right], which is greater than height[left], so for the bar at left the water level equals left_max (the smaller of left_max and the right maximum). We can finalize left immediately: water += left_max - height[left] when height[left] is below left_max, or update left_max otherwise. The symmetric case handles height[right] <= height[left]. Each step finalizes exactly one bar, so every bar is processed once.


STEP-BY-STEP THINKING

1. Write the formula for one bar: min(max left, max right) - height.
2. Brute force it to see the repeated work.
3. Precompute prefix and suffix maxima to get O(n) with arrays.
4. Observe that you only need the smaller of the two sides, which suggests two pointers.
5. Process the pointer at the smaller bar and update its running maximum.
6. Compare the stack and arrays versions in tests.


DRY RUN — DETAILED WALKTHROUGH

height = [0,1,0,2,1,0,1,3,2,1,2,1]
left=0 (0), right=11 (1): 0 < 1 -> left side. left_max=0, water+=0, left=1
left=1 (1) vs right=11 (1): not smaller -> right side. right_max=1, water+=0, right=10
left=1 (1) vs right=10 (2): 1 < 2 -> left. left_max=1, water+=0, left=2
left=2 (0): 0 < 2 -> left. water += 1-0 = 1, left=3
left=3 (2) vs right=10 (2): not smaller -> right. right_max=2, right=9
right=9 (1): water += 2-1 = 1 (total 2), right=8
right=8 (2): not below right_max -> right_max stays 2, right=7
left=3 (2) vs right=7 (3): 2 < 3 -> left. left_max=2, left=4
left=4 (1): water += 1 (total 3), left=5
left=5 (0): water += 2 (total 5), left=6
left=6 (1): water += 1 (total 6), left=7 -> left == right stop
answer = 6


EDGE CASES TO TEST

- Fewer than 3 bars: 0.
- Strictly increasing or decreasing: 0.
- A single deep valley between two tall bars.
- Plateaus (equal heights).
- All zeros.
- Huge heights: values fit in Python integers.


COMMON INTERVIEW MISTAKES

1. Forgetting that water cannot be negative (use max with 0, or only add when below the max).
2. Using the current bar instead of the running maximum on the other side.
3. Moving the pointer at the taller bar.
4. Mixing up the stack version's width formula (i - stack[-1] - 1).


REUSABLE PATTERN TEMPLATE

left, right = 0, len(height) - 1
left_max = right_max = water = 0
while left < right:
    if height[left] < height[right]:
        left_max = max(left_max, height[left])
        water += left_max - height[left]
        left += 1
    else:
        right_max = max(right_max, height[right])
        water += right_max - height[right]
        right -= 1


COMPLEXITY ANALYSIS

Brute force O(n^2) time, O(1) space. Prefix/suffix arrays O(n) time, O(n) space. Stack O(n) time, O(n) space (each bar pushed and popped once). Two pointers O(n) time, O(1) space.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"The water above a bar is min(tallest bar to its left, tallest bar to its right) minus its own height. With two pointers I keep left_max and right_max and always move the pointer that stands on the smaller bar: since the other side has a bar at least as tall, the smaller side's water level is determined only by its own maximum. I add left_max - height at each step. One pass, O(n) time, O(1) space."


PATTERN MEMORY

Water or area between walls: the smaller side decides, so move the pointer at the smaller bar. The same idea appears in Container With Most Water.


REVISION CHECKLIST

[ ] Write the one-bar formula.
[ ] Know the prefix and suffix arrays version.
[ ] Know the stack version.
[ ] Explain why the smaller side is safe.
[ ] State O(n) time and O(1) space.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Two pointers with running maxima: it is O(n) time and O(1) space, and the standard hard-problem answer.

ADDITIONAL IMPLEMENTATION: The brute force, the prefix/suffix arrays and the monotonic stack versions are included and compared with the two pointer solution on random elevation maps.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


def trap(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    left_max = right_max = water = 0
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water


class Solution:
    def trap(self, height: list[int]) -> int:
        return trap(height)


def run_tests() -> None:
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap([4, 2, 0, 3, 2, 5]) == 9
    assert trap([]) == 0
    assert trap([3]) == 0
    assert trap([1, 2, 3]) == 0
    assert trap([3, 2, 1]) == 0
    assert trap([3, 0, 3]) == 3
    assert trap([2, 2, 2]) == 0
    print("All Trapping Rain Water test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def trap_brute_force(height: list[int]) -> int:
    """O(n^2) time: water above each bar from its left and right maxima."""
    total = 0
    for i in range(len(height)):
        left_max = max(height[:i + 1])
        right_max = max(height[i:])
        total += min(left_max, right_max) - height[i]
    return total


def trap_prefix_suffix(height: list[int]) -> int:
    """O(n) time and O(n) space: precomputed prefix and suffix maxima."""
    n = len(height)
    if n == 0:
        return 0
    left_max, right_max = [0] * n, [0] * n
    left_max[0] = height[0]
    for i in range(1, n):
        left_max[i] = max(left_max[i - 1], height[i])
    right_max[n - 1] = height[n - 1]
    for i in range(n - 2, -1, -1):
        right_max[i] = max(right_max[i + 1], height[i])
    return sum(min(left_max[i], right_max[i]) - height[i] for i in range(n))


def trap_stack(height: list[int]) -> int:
    """O(n) time and O(n) space: monotonic stack, water layer by layer."""
    stack, water = [], 0
    for i, h in enumerate(height):
        while stack and h > height[stack[-1]]:
            bottom = stack.pop()
            if not stack:
                break
            width = i - stack[-1] - 1
            water += width * (min(height[stack[-1]], h) - height[bottom])
        stack.append(i)
    return water


def run_additional_tests() -> None:
    rng = random.Random(18)
    for _ in range(500):
        height = [rng.randint(0, 6) for _ in range(rng.randint(1, 12))]
        expected = trap_brute_force(height)
        assert trap(height) == expected
        assert trap_prefix_suffix(height) == expected
        assert trap_stack(height) == expected
    print("Brute force, prefix/suffix, stack and two-pointer Trapping Rain Water approaches passed (500 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
