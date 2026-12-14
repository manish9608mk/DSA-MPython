"""
611. VALID TRIANGLE NUMBER
LeetCode: https://leetcode.com/problems/valid-triangle-number/
Difficulty: Medium

PROBLEM
Given an integer array nums, return the number of triplets chosen from the array that can make triangles if we take them as side lengths of a triangle. Three lengths a <= b <= c form a triangle exactly when a + b > c.

Example 1: nums = [2,2,3,4] -> 3 (2,3,4), (2,3,4) using the other 2, and (2,2,3)
Example 2: nums = [4,2,3,4] -> 4
Constraints: 1 <= n <= 1000, 0 <= nums[i] <= 1000.

PATTERN
Sort + fix the largest side + Two Pointers counting in bulk

APPROACH 1 — BRUTE FORCE
Check every triple of indices (i, j, k) and test all three triangle inequalities.
Time O(n^3), space O(1).

APPROACH 2 — SORT + BINARY SEARCH
Sort. For each pair (i, j) with i < j, the valid third sides k > j are those with nums[k] < nums[i] + nums[j]. Count them with bisect_left.
Time O(n^2 log n), space O(1).

APPROACH 3 — SORT + FIX LARGEST + TWO POINTERS (OPTIMAL)
Sort. Fix the largest side nums[k]. Use i = 0 and j = k - 1. If nums[i] + nums[j] > nums[k], then every index from i to j - 1 works together with j, so add j - i and decrease j; otherwise increase i.
Time O(n^2), space O(1).

DRY RUN
[2,2,3,4], k=3 (4): i=0 (2), j=2 (3): 2+3=5 > 4 -> add j-i=2 (pairs (2,3) and (2,3)), j=1. i=0, j=1: 2+2=4 > 4 false -> i=1 stop. k=2 (3): i=0 (2), j=1 (2): 2+2=4 > 3 -> add 1. Total 3.

EDGE CASES
- Fewer than 3 numbers: 0.
- Zeros never form a triangle (0 + b > c fails).
- All numbers equal: n choose 3.
- Equal sides count as different triples if they come from different indices.

COMPLEXITY
O(n^2) time because each k needs one O(k) two pointer sweep, and O(1) extra space apart from sorting.

INTERVIEW EXPLANATION
"A triple forms a triangle when the sum of the two smaller sides is greater than the largest. I sort the array, fix the largest side at index k, and use two pointers i and j below it. If nums[i] + nums[j] is greater than nums[k], then all indices from i to j - 1 also work with j, so I add j - i at once and move j down; otherwise I move i up. The total is O(n^2)."

COMMON MISTAKES
- Not sorting, so the triangle check needs all three inequalities.
- Using >= instead of > (degenerate triangles are invalid).
- Moving both pointers after counting.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

After sorting, the only inequality that can fail is a + b > c with c the largest. For a fixed largest side, the pairs that work form a staircase region that two pointers can count in bulk.


APPROACH ANALYSIS

APPROACH 1 — BRUTE FORCE
Check every triple of indices (i, j, k) and test all three triangle inequalities.
Time O(n^3), space O(1).
Trade-off: 1000^3 / 6 is about 166 million checks: too slow.

APPROACH 2 — SORT + BINARY SEARCH
Sort. For each pair (i, j) with i < j, the valid third sides k > j are those with nums[k] < nums[i] + nums[j]. Count them with bisect_left.
Time O(n^2 log n), space O(1).
Trade-off: Fast enough for n = 1000, and easy to write.

APPROACH 3 — SORT + FIX LARGEST + TWO POINTERS (OPTIMAL)
Sort. Fix the largest side nums[k]. Use i = 0 and j = k - 1. If nums[i] + nums[j] > nums[k], then every index from i to j - 1 works together with j, so add j - i and decrease j; otherwise increase i.
Time O(n^2), space O(1).
Trade-off: Counts many triples at once, which is the interesting part of the technique.


WHY THE RECOMMENDED APPROACH WORKS

Fix k and consider the pair (i, j) with i < j < k. If nums[i] + nums[j] > nums[k], then for any i' between i and j - 1 we have nums[i'] >= nums[i], so nums[i'] + nums[j] > nums[k] as well; this gives j - i valid pairs that end at j, and j can be decreased because all pairs ending at j are counted. If nums[i] + nums[j] <= nums[k], then nums[i] + any smaller j' also fails, so i can be increased. Each step removes one index, so the sweep for k takes O(k).


STEP-BY-STEP THINKING

1. Observe that the triangle condition becomes a + b > c after sorting.
2. Fix c as the largest side at index k, moving k from the end.
3. Place i at the start and j just below k.
4. When the sum exceeds c, count all pairs from i to j - 1 and decrease j.
5. Otherwise increase i.
6. Verify on random arrays against the brute force.


DRY RUN — DETAILED WALKTHROUGH

nums = [4,2,3,4] -> sorted [2,3,4,4]
k=3 (4): i=0 (2), j=2 (4): 2+4=6 > 4 -> count += 2-0 = 2 (pairs (2,4) from index 0 and (3,4) from index 1), j=1
         i=0, j=1: 2+3=5 > 4 -> count += 1 (pair (2,3)), j=0 stop -> count = 3
k=2 (4): i=0 (2), j=1 (3): 2+3=5 > 4 -> count += 1, j=0 stop -> count = 4
k=1 (3): loop needs k >= 2 -> stop
answer = 4


EDGE CASES TO TEST

- Fewer than 3 numbers: 0.
- Zeros never form a triangle (0 + b > c fails).
- All numbers equal: n choose 3.
- Equal sides count as different triples if they come from different indices.
- Degenerate triple a + b == c is not valid.


COMMON INTERVIEW MISTAKES

1. Not sorting, so the triangle check needs all three inequalities.
2. Using >= instead of > (degenerate triangles are invalid).
3. Moving both pointers after counting.
4. Counting each value only once and ignoring duplicates at different indices.


REUSABLE PATTERN TEMPLATE

nums.sort()
count = 0
for k in range(len(nums) - 1, 1, -1):
    i, j = 0, k - 1
    while i < j:
        if nums[i] + nums[j] > nums[k]:
            count += j - i
            j -= 1
        else:
            i += 1


COMPLEXITY ANALYSIS

Brute force O(n^3). Binary search O(n^2 log n). Two pointers O(n^2): for each k, i and j together move at most k times.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"A triple forms a triangle when the sum of the two smaller sides is greater than the largest. I sort the array, fix the largest side at index k, and use two pointers i and j below it. If nums[i] + nums[j] is greater than nums[k], then all indices from i to j - 1 also work with j, so I add j - i at once and move j down; otherwise I move i up. The total is O(n^2)."


PATTERN MEMORY

Count triples with a sum condition: sort, fix the largest (or one fixed element), and count pairs in bulk with two pointers by adding j - i.


REVISION CHECKLIST

[ ] Sort first.
[ ] Use strict >.
[ ] Fix the largest side.
[ ] Add j - i when the condition holds.
[ ] State O(n^2).


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Sort + fix the largest side + two pointers counting in bulk. It shows the key idea of counting ranges instead of single items.

ADDITIONAL IMPLEMENTATION: The brute force and binary search approaches are included and compared against the two pointer count on random arrays.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


from itertools import combinations


def triangle_number(nums: list[int]) -> int:
    nums = sorted(nums)
    count = 0
    for k in range(len(nums) - 1, 1, -1):
        i, j = 0, k - 1
        while i < j:
            if nums[i] + nums[j] > nums[k]:
                count += j - i
                j -= 1
            else:
                i += 1
    return count


class Solution:
    def triangleNumber(self, nums: list[int]) -> int:
        return triangle_number(nums)


def run_tests() -> None:
    assert triangle_number([2, 2, 3, 4]) == 3
    assert triangle_number([4, 2, 3, 4]) == 4
    assert triangle_number([1, 1, 1, 1]) == 4
    assert triangle_number([0, 0, 0]) == 0
    assert triangle_number([1]) == 0
    assert triangle_number([1, 2, 3]) == 0                  # 1 + 2 == 3 is degenerate
    assert triangle_number([0, 5, 5]) == 0
    print("All Valid Triangle Number test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def triangle_number_brute_force(nums: list[int]) -> int:
    """O(n^3) time: check all three triangle inequalities for every triple."""
    count = 0
    for a, b, c in combinations(nums, 3):
        if a + b > c and a + c > b and b + c > a:
            count += 1
    return count


def triangle_number_binary_search(nums: list[int]) -> int:
    """O(n^2 log n) time: for each pair count the third sides smaller than their sum."""
    nums = sorted(nums)
    count = 0
    for i in range(len(nums) - 2):
        for j in range(i + 1, len(nums) - 1):
            k = bisect_left(nums, nums[i] + nums[j])      # first index with value >= a + b
            count += max(0, k - (j + 1))
    return count


def run_additional_tests() -> None:
    rng = random.Random(14)
    for _ in range(300):
        nums = [rng.randint(0, 8) for _ in range(rng.randint(0, 10))]
        expected = triangle_number_brute_force(nums)
        assert triangle_number(nums) == expected
        assert triangle_number_binary_search(nums) == expected
    print("Brute force, binary search and two-pointer Valid Triangle Number approaches passed (300 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
