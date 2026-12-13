"""
06. FRUIT INTO BASKETS
=====================
LeetCode: 904
Difficulty: Medium
Pattern: Variable-size Sliding Window + Frequency Dictionary

PROBLEM
-------
You are given an integer array `fruits`, where fruits[i] represents the type
of fruit on the i-th tree. The trees are arranged in a row.

You have two baskets. Each basket can hold only one type of fruit, but each
basket can hold an unlimited quantity of that type.
Starting from any tree, you must pick exactly one fruit from every tree while
moving only to the right. You must stop when you reach a tree whose fruit
cannot fit into either basket.

Return the maximum number of fruits you can collect.

In simpler terms: find the length of the longest contiguous subarray that
contains at most two distinct values.

EXAMPLE
-------
fruits = [1, 2, 1]
Output: 3
Explanation: All three trees contain only two fruit types: 1 and 2.

fruits = [0, 1, 2, 2]
Output: 3
Explanation: The best segment is [1, 2, 2].

fruits = [1, 2, 3, 2, 2]
Output: 4
Explanation: The best segment is [2, 3, 2, 2].

KEY OBSERVATION
---------------
The question asks for the longest contiguous segment with at most two distinct
values. This is the general "longest window with at most k distinct values"
pattern, where k = 2.

APPROACH 1: BRUTE FORCE
----------------------
Start at every index and expand the ending index. Keep a frequency dictionary
for the current segment. Stop expanding when more than two distinct values are
present. Track the maximum segment length.

Time:  O(n^2) average
Space: O(1) because the dictionary contains at most three keys before stopping

APPROACH 2: VARIABLE SLIDING WINDOW (OPTIMAL)
---------------------------------------------
Maintain a dictionary with the count of each fruit type in the current window.

For each right index:
1. Add fruits[right] to the frequency dictionary.
2. If there are more than two distinct types, shrink from the left.
3. When removing a fruit makes its count zero, delete that dictionary key.
4. Once at most two types remain, update the maximum window length.

The left and right pointers each move forward at most n times.

Time:  O(n) average
Space: O(1) auxiliary space, because the valid window has at most two keys

IMPORTANT DETAIL
----------------
Delete a key when its count becomes zero. Otherwise, len(counts) would include
a fruit type that is no longer present in the window.

Run this file directly to execute the included tests.
"""

from typing import Dict, List


def total_fruit_brute(fruits: List[int]) -> int:
    """Brute-force expansion from every start: O(n^2) average time."""
    best = 0

    for start in range(len(fruits)):
        counts: Dict[int, int] = {}

        for right in range(start, len(fruits)):
            fruit = fruits[right]
            counts[fruit] = counts.get(fruit, 0) + 1

            if len(counts) > 2:
                break

            best = max(best, right - start + 1)

    return best


def total_fruit(fruits: List[int]) -> int:
    """Optimal longest-window solution: at most two distinct fruit types."""
    counts: Dict[int, int] = {}
    left = 0
    best = 0

    for right, fruit in enumerate(fruits):
        counts[fruit] = counts.get(fruit, 0) + 1

        # More than two fruit types makes the current window invalid.
        while len(counts) > 2:
            outgoing_fruit = fruits[left]
            counts[outgoing_fruit] -= 1

            # Remove fruit types that no longer occur in the window.
            if counts[outgoing_fruit] == 0:
                del counts[outgoing_fruit]

            left += 1

        # The window is now valid: it contains at most two distinct types.
        best = max(best, right - left + 1)

    return best


class Solution:
    """LeetCode-compatible solution class."""

    def totalFruit(self, fruits: List[int]) -> int:
        return total_fruit(fruits)


def run_tests() -> None:
    test_cases = [
        ([1, 2, 1], 3),
        ([0, 1, 2, 2], 3),
        ([1, 2, 3, 2, 2], 4),
        ([3, 3, 3, 3], 4),
        ([1], 1),
        ([], 0),
        ([1, 2, 3, 4], 2),
        ([1, 2, 1, 2, 3], 4),
    ]

    for fruits, expected in test_cases:
        actual = total_fruit(fruits)
        assert actual == expected, (
            f"fruits={fruits}: expected {expected}, got {actual}"
        )
        assert total_fruit_brute(fruits) == expected

    print("All Fruit Into Baskets tests passed.")


if __name__ == "__main__":
    run_tests()
