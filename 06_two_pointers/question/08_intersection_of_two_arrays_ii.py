"""
350. INTERSECTION OF TWO ARRAYS II
LeetCode: https://leetcode.com/problems/intersection-of-two-arrays-ii/
Difficulty: Easy

PROBLEM
Given two integer arrays nums1 and nums2, return an array of their intersection. Each element in the result must appear as many times as it shows in both arrays. The result may be in any order.

Example 1: nums1 = [1,2,2,1], nums2 = [2,2] -> [2,2]
Example 2: nums1 = [4,9,5], nums2 = [9,4,9,8,4] -> [4,9] (or [9,4])
Constraints: 1 <= n, m <= 1000, 0 <= values <= 1000.
Follow-ups: What if the arrays are already sorted? What if nums1 is much smaller than nums2? What if nums2 is stored on disk and cannot be loaded into memory at once?

PATTERN
Two Pointers on two sorted arrays (or a frequency map)

APPROACH 1 — BRUTE FORCE WITH REMOVAL
For each value in nums1 find the first equal value in a copy of nums2, add it to the answer and remove it from the copy.
Time O(n * m), space O(m).

APPROACH 2 — HASH MAP OF COUNTS
Count the values of the smaller array in a dictionary. Scan the other array; if the count of a value is positive, add it to the result and decrease the count.
Time O(n + m), space O(min(n, m)).

APPROACH 3 — SORT + TWO POINTERS (OPTIMAL FOR SORTED DATA)
Sort both arrays. Keep one pointer in each array. If the values are equal, add the value and move both pointers; if one is smaller, move that pointer forward.
Time O(n log n + m log m) for the sorts, O(n + m) for the scan, extra space O(1) apart from the output.

DRY RUN
nums1 sorted [1,1,2,2], nums2 sorted [2,2]: i=0 (1) < j=0 (2) -> i=1; 1 < 2 -> i=2; 2 == 2 -> take 2, i=3, j=1; 2 == 2 -> take 2, j=2 (end). Result [2,2].

EDGE CASES
- No common elements -> empty list.
- One array empty.
- Different multiplicities: [1,2,2,1] and [2] -> [2].
- All elements equal in both arrays.

COMPLEXITY
Sorted two pointers: O(n + m) after sorting, O(1) extra space. Hash map: O(n + m) time, O(min(n, m)) space.

INTERVIEW EXPLANATION
"If the arrays are sorted, I use two pointers: equal values are taken and both pointers move, otherwise I move the pointer at the smaller value. If they are unsorted I can either sort first or count the smaller array with a hash map. If nums2 is on disk I keep the counts of the smaller array in memory and stream the other one, because each value is looked up once."

COMMON MISTAKES
- Using a set, which loses the multiplicities.
- Not decreasing the count after using it.
- Forgetting to sort before using two pointers.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

Matching equal values with multiplicities is a merge-style walk on sorted data, or a counting problem on unsorted data. The minimum of the two counts of each value is the answer.


APPROACH ANALYSIS

APPROACH 1 — BRUTE FORCE WITH REMOVAL
For each value in nums1 find the first equal value in a copy of nums2, add it to the answer and remove it from the copy.
Time O(n * m), space O(m).
Trade-off: Easy to reason about, but quadratic.

APPROACH 2 — HASH MAP OF COUNTS
Count the values of the smaller array in a dictionary. Scan the other array; if the count of a value is positive, add it to the result and decrease the count.
Time O(n + m), space O(min(n, m)).
Trade-off: Best for unsorted data, and the right answer when one array is small or the other is streamed from disk.

APPROACH 3 — SORT + TWO POINTERS (OPTIMAL FOR SORTED DATA)
Sort both arrays. Keep one pointer in each array. If the values are equal, add the value and move both pointers; if one is smaller, move that pointer forward.
Time O(n log n + m log m) for the sorts, O(n + m) for the scan, extra space O(1) apart from the output.
Trade-off: When the arrays are already sorted this is O(n + m) with O(1) space, which is the best answer to the first follow-up.


WHY THE RECOMMENDED APPROACH WORKS

After sorting, equal values form blocks. At each step the smaller of the two current values cannot appear in the other array at a later position (all later values there are at least as large), so it is safe to skip it. When both are equal we pair them and consume one copy from each array, so the number of pairs for a value is min(count1, count2).


STEP-BY-STEP THINKING

1. Ask whether duplicates matter: yes, so no set.
2. Decide: sorted data or a hash map of counts?
3. For two pointers, sort both arrays first.
4. Compare the current values and move the pointer at the smaller value.
5. On equality, record the value and move both.
6. Discuss the three follow-ups.


DRY RUN — DETAILED WALKTHROUGH

nums1 = [4,9,5] -> sorted [4,5,9]; nums2 = [9,4,9,8,4] -> sorted [4,4,8,9,9]
i=0, j=0: 4 == 4 -> take 4, i=1, j=1
i=1 (5), j=1 (4): 5 > 4 -> j=2
i=1 (5), j=2 (8): 5 < 8 -> i=2
i=2 (9), j=2 (8): 9 > 8 -> j=3
i=2 (9), j=3 (9): equal -> take 9, i=3 -> stop
result = [4,9]


EDGE CASES TO TEST

- No common elements -> empty list.
- One array empty.
- Different multiplicities: [1,2,2,1] and [2] -> [2].
- All elements equal in both arrays.
- Order of the result does not matter, so compare sorted results in tests.


COMMON INTERVIEW MISTAKES

1. Using a set, which loses the multiplicities.
2. Not decreasing the count after using it.
3. Forgetting to sort before using two pointers.
4. Moving both pointers when the values differ.


REUSABLE PATTERN TEMPLATE

nums1.sort(); nums2.sort()
i = j = 0
result = []
while i < len(nums1) and j < len(nums2):
    if nums1[i] == nums2[j]:
        result.append(nums1[i]); i += 1; j += 1
    elif nums1[i] < nums2[j]:
        i += 1
    else:
        j += 1


COMPLEXITY ANALYSIS

Brute force O(n * m). Hash map O(n + m) time with O(min(n, m)) space. Sort plus two pointers O(n log n + m log m) time; if the arrays are already sorted the scan alone is O(n + m) time and O(1) extra space.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"If the arrays are sorted, I use two pointers: equal values are taken and both pointers move, otherwise I move the pointer at the smaller value. If they are unsorted I can either sort first or count the smaller array with a hash map. If nums2 is on disk I keep the counts of the smaller array in memory and stream the other one, because each value is looked up once."


PATTERN MEMORY

Intersection with duplicates: sorted -> two pointers, unsorted -> counts of the smaller array. Disk follow-up: keep the smaller array's counts in memory and stream the larger one.


REVISION CHECKLIST

[ ] Do not use a set when multiplicities matter.
[ ] Sort first for two pointers.
[ ] Know the hash map solution.
[ ] Answer the three follow-ups.
[ ] State the complexities of each.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Hash map of counts for unsorted input; sort plus two pointers when the arrays are sorted or O(1) extra space is requested.

ADDITIONAL IMPLEMENTATION: Brute force, the Counter solution and the two pointer solution are all implemented and cross-checked with random tests.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


def intersect(nums1: list[int], nums2: list[int]) -> list[int]:
    a, b = sorted(nums1), sorted(nums2)
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            result.append(a[i])
            i += 1
            j += 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1
    return result


class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        return intersect(nums1, nums2)


def run_tests() -> None:
    assert sorted(intersect([1, 2, 2, 1], [2, 2])) == [2, 2]
    assert sorted(intersect([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]
    assert intersect([1, 2, 3], [4, 5, 6]) == []
    assert intersect([], [1]) == []
    assert intersect([1, 1, 1], [1]) == [1]
    assert sorted(intersect([3, 1, 2], [1, 3, 2])) == [1, 2, 3]
    print("All Intersection of Two Arrays II test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def intersect_brute_force(nums1: list[int], nums2: list[int]) -> list[int]:
    """O(n * m) time: remove each match from a copy of nums2."""
    remaining = list(nums2)
    result = []
    for x in nums1:
        if x in remaining:
            remaining.remove(x)
            result.append(x)
    return result


def intersect_hash_map(nums1: list[int], nums2: list[int]) -> list[int]:
    """O(n + m) time, O(min(n, m)) space: count the smaller array."""
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    counts = Counter(nums1)
    result = []
    for x in nums2:
        if counts[x] > 0:
            result.append(x)
            counts[x] -= 1
    return result


def run_additional_tests() -> None:
    rng = random.Random(8)
    for _ in range(400):
        a = [rng.randint(0, 6) for _ in range(rng.randint(0, 10))]
        b = [rng.randint(0, 6) for _ in range(rng.randint(0, 10))]
        expected = sorted((Counter(a) & Counter(b)).elements())
        assert sorted(intersect(a, b)) == expected
        assert sorted(intersect_brute_force(a, b)) == expected
        assert sorted(intersect_hash_map(a, b)) == expected
    print("Brute force, hash map and two-pointer Intersection of Two Arrays II approaches passed (400 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
