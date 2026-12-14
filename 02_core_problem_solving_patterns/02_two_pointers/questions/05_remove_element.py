"""
27. REMOVE ELEMENT
LeetCode: https://leetcode.com/problems/remove-element/
Difficulty: Easy

PROBLEM
Given an integer array nums and an integer val, remove all occurrences of val in nums in place. The order of the other elements may be changed. Return k, the number of elements that are not equal to val. The first k elements of nums must contain the elements that are not val. What is stored after the first k positions does not matter.

Example 1: nums = [3,2,2,3], val = 3 -> k = 2, nums = [2,2,_,_]
Example 2: nums = [0,1,2,2,3,0,4,2], val = 2 -> k = 5, nums = [0,1,4,0,3,_,_,_] (any order)
Constraints: 0 <= n <= 100, 0 <= nums[i] <= 50, 0 <= val <= 100. Use O(1) extra space.

PATTERN
Two Pointers (same direction: reader and writer), and the opposite-ends variant

APPROACH 1 — NEW LIST (EXTRA SPACE)
Build a new list with every element not equal to val, then copy it back into nums.
Time O(n), space O(n).

APPROACH 2 — READER AND WRITER (OPTIMAL FOR STABLE ORDER)
fast scans every element. When nums[fast] != val, write it at nums[slow] and increase slow. The first slow elements are the answer.
Time O(n), space O(1).

APPROACH 3 — SWAP WITH THE LAST ELEMENT (FEWER WRITES)
Scan i from the left with a shrinking length n. When nums[i] == val, copy the last element into position i and decrease n without moving i (the copied value must be checked again). Otherwise move i.
Time O(n), space O(1).

DRY RUN
[3,2,2,3], val=3: fast=0 is 3 skip; fast=1 write 2 at slow=0; fast=2 write 2 at slow=1; fast=3 is 3 skip. k=2, nums starts with [2,2].

EDGE CASES
- Empty array -> k = 0.
- val is not present -> k = n, nothing changes.
- All elements equal to val -> k = 0.
- val at the beginning, at the end, and consecutive.

COMPLEXITY
Reader-writer and swap-with-last are both O(n) time and O(1) space; the swap version writes fewer elements when val is rare.

INTERVIEW EXPLANATION
"I use two pointers moving in the same direction. The fast pointer reads each element and the slow pointer marks where the next kept element goes. When the current element is not val I write it at slow and advance slow. In the end slow is the new length, in O(n) time and O(1) space."

COMMON MISTAKES
- Returning the wrong length (slow vs slow + 1 confusion).
- Using list.remove() in a loop, which is O(n^2).
- Advancing i after copying the last element in the swap version: the copied element has not been checked yet.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

The array becomes two zones: a kept prefix nums[0:slow] that is already clean, and the part that has not been read yet. The writer pointer only needs to know where the next kept element should go.


APPROACH ANALYSIS

APPROACH 1 — NEW LIST (EXTRA SPACE)
Build a new list with every element not equal to val, then copy it back into nums.
Time O(n), space O(n).
Trade-off: Simple but it violates the in-place requirement.

APPROACH 2 — READER AND WRITER (OPTIMAL FOR STABLE ORDER)
fast scans every element. When nums[fast] != val, write it at nums[slow] and increase slow. The first slow elements are the answer.
Time O(n), space O(1).
Trade-off: Keeps the order of the kept elements, but writes every kept element even if it is already in place.

APPROACH 3 — SWAP WITH THE LAST ELEMENT (FEWER WRITES)
Scan i from the left with a shrinking length n. When nums[i] == val, copy the last element into position i and decrease n without moving i (the copied value must be checked again). Otherwise move i.
Time O(n), space O(1).
Trade-off: Does the minimum number of writes when val is rare, but changes the order of elements (allowed here).


WHY THE RECOMMENDED APPROACH WORKS

Invariant: nums[0:slow] contains exactly the elements of nums[0:fast] that are not equal to val, in their original order. When nums[fast] != val we append it to the prefix; otherwise the prefix is unchanged. At the end fast = n, so the prefix holds all the kept elements and its length slow is the answer.


STEP-BY-STEP THINKING

1. Notice that only the first k elements matter, so we can overwrite in place.
2. Keep a write index slow starting at 0.
3. Scan with fast over the entire array.
4. Write only elements that are not val.
5. Return slow.
6. Consider the swap variant when val is rare.


DRY RUN — DETAILED WALKTHROUGH

nums = [0,1,2,2,3,0,4,2], val = 2
fast=0 (0): write at slow=0 -> slow=1
fast=1 (1): write at slow=1 -> slow=2
fast=2 (2): skip
fast=3 (2): skip
fast=4 (3): write at slow=2 -> slow=3
fast=5 (0): write at slow=3 -> slow=4
fast=6 (4): write at slow=4 -> slow=5
fast=7 (2): skip
k = 5 and nums[:5] = [0,1,3,0,4]


EDGE CASES TO TEST

- Empty array -> k = 0.
- val is not present -> k = n, nothing changes.
- All elements equal to val -> k = 0.
- val at the beginning, at the end, and consecutive.
- Single element equal or not equal to val.


COMMON INTERVIEW MISTAKES

1. Returning the wrong length (slow vs slow + 1 confusion).
2. Using list.remove() in a loop, which is O(n^2).
3. Advancing i after copying the last element in the swap version: the copied element has not been checked yet.
4. Deleting from the list while iterating over it.


REUSABLE PATTERN TEMPLATE

slow = 0
for fast in range(len(nums)):
    if nums[fast] != val:       # keep this element
        nums[slow] = nums[fast]
        slow += 1
return slow


COMPLEXITY ANALYSIS

Extra list: O(n) time and O(n) space. Reader-writer: exactly n reads and at most n writes, O(1) space. Swap with the last element: each step either advances i or shrinks n, so at most n steps, O(1) space, and at most one write per removed element.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"I use two pointers moving in the same direction. The fast pointer reads each element and the slow pointer marks where the next kept element goes. When the current element is not val I write it at slow and advance slow. In the end slow is the new length, in O(n) time and O(1) space."


PATTERN MEMORY

In-place filter: a reader that looks at every element and a writer that marks the end of the clean prefix. The same template solves Move Zeroes and Remove Duplicates.


REVISION CHECKLIST

[ ] Explain the invariant of the prefix.
[ ] Return slow, not slow + 1.
[ ] Know the swap-with-last variant.
[ ] Never delete while iterating.
[ ] State O(n) time and O(1) space.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Reader-writer two pointers. It is the standard template for every in-place filtering problem.

ADDITIONAL IMPLEMENTATION: The new-list version and the swap-with-last version are included, and all are checked against each other with random tests.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


def remove_element(nums: list[int], val: int) -> int:
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != val:
            nums[slow] = nums[fast]
            slow += 1
    return slow


class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        return remove_element(nums, val)


def check(func, original, val) -> None:
    nums = list(original)
    k = func(nums, val)
    expected = [x for x in original if x != val]
    assert k == len(expected)
    assert sorted(nums[:k]) == sorted(expected)


def run_tests() -> None:
    check(remove_element, [3, 2, 2, 3], 3)
    check(remove_element, [0, 1, 2, 2, 3, 0, 4, 2], 2)
    check(remove_element, [], 1)
    check(remove_element, [1], 1)
    check(remove_element, [1], 2)
    check(remove_element, [4, 4, 4], 4)
    nums = [3, 2, 2, 3]
    assert remove_element(nums, 3) == 2 and nums[:2] == [2, 2]
    print("All Remove Element test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def remove_element_new_list(nums: list[int], val: int) -> int:
    """O(n) time and O(n) space: build a new list and copy it back."""
    kept = [x for x in nums if x != val]
    nums[:len(kept)] = kept
    return len(kept)


def remove_element_swap_last(nums: list[int], val: int) -> int:
    """O(n) time and O(1) space: overwrite removed values with the last element."""
    i, n = 0, len(nums)
    while i < n:
        if nums[i] == val:
            nums[i] = nums[n - 1]
            n -= 1                      # do not advance i: the moved value is unchecked
        else:
            i += 1
    return n


def run_additional_tests() -> None:
    rng = random.Random(5)
    for _ in range(400):
        original = [rng.randint(0, 4) for _ in range(rng.randint(0, 12))]
        val = rng.randint(0, 5)
        for func in (remove_element, remove_element_new_list, remove_element_swap_last):
            check(func, original, val)
    print("New list, reader-writer and swap-with-last Remove Element approaches passed (400 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
