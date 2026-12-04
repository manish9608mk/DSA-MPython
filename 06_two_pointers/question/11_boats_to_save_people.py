"""
881. BOATS TO SAVE PEOPLE
LeetCode: https://leetcode.com/problems/boats-to-save-people/
Difficulty: Medium

PROBLEM
You are given an array people where people[i] is the weight of the i-th person, and an infinite number of boats where each boat can carry a maximum weight of limit. Each boat carries at most two people at the same time, provided the sum of their weights is at most limit. Return the minimum number of boats to carry every given person.

Example 1: people = [1,2], limit = 3 -> 1
Example 2: people = [3,2,2,1], limit = 3 -> 3 (boats: (1,2), (2), (3))
Example 3: people = [3,5,3,4], limit = 5 -> 4
Constraints: 1 <= n <= 5*10^4, 1 <= people[i] <= limit <= 3*10^4.

PATTERN
Greedy + Sorting + Two Pointers (pair the heaviest with the lightest)

APPROACH 1 — BRUTE FORCE (EXACT SEARCH)
Try every way to pair the first person with someone else or send them alone, recursively, and take the minimum number of boats. Only usable for tiny inputs.
Time exponential, space O(n).

APPROACH 2 — SORT + TWO POINTERS (OPTIMAL)
Sort the weights. The heaviest person must take a boat. If the lightest person can share it, take both; otherwise the heaviest goes alone. Move the pointers accordingly.
Time O(n log n), space O(1) extra.

APPROACH 3 — COUNTING SORT + TWO POINTERS
Because weights are at most limit, sort by counting occurrences (O(n + limit)), then use the same two pointer loop.
Time O(n + limit), space O(limit).

DRY RUN
people=[3,2,2,1], limit=3 sorted [1,2,2,3]: heaviest 3 + lightest 1 = 4 > 3 -> 3 alone (boat 1). Heaviest 2 + lightest 1 = 3 <= 3 -> together (boat 2). Remaining 2 alone (boat 3). Total 3.

EDGE CASES
- Everyone weighs exactly limit: each person needs their own boat.
- All people very light: pairs fill every boat, n // 2 rounded up.
- Single person.
- Odd number of people.

COMPLEXITY
Sorting O(n log n), then a single pass of the two pointers O(n). O(1) extra space.

INTERVIEW EXPLANATION
"Each boat carries at most two people, so I sort the weights and look at the heaviest person. That person needs a boat; if the lightest person fits with them I take both, otherwise the heavy one goes alone, since nobody else would fit either. I move the pointers inward and count boats. The sort makes it O(n log n)."

COMMON MISTAKES
- Trying to pair the heaviest with the closest lighter person instead of the lightest.
- Forgetting to count the boat when the pointers meet on a single person.
- Moving both pointers when the pair does not fit.


DETAILED STUDY NOTES — READ THIS BEFORE CODING

CORE IDEA

The heaviest remaining person always uses one boat. Pairing them with the lightest remaining person is the best possible use of that boat: if the lightest does not fit, nobody does.


APPROACH ANALYSIS

APPROACH 1 — BRUTE FORCE (EXACT SEARCH)
Try every way to pair the first person with someone else or send them alone, recursively, and take the minimum number of boats. Only usable for tiny inputs.
Time exponential, space O(n).
Trade-off: Not practical, but it proves the greedy answer is correct on small cases.

APPROACH 2 — SORT + TWO POINTERS (OPTIMAL)
Sort the weights. The heaviest person must take a boat. If the lightest person can share it, take both; otherwise the heaviest goes alone. Move the pointers accordingly.
Time O(n log n), space O(1) extra.
Trade-off: The expected answer. The greedy choice is provably optimal.

APPROACH 3 — COUNTING SORT + TWO POINTERS
Because weights are at most limit, sort by counting occurrences (O(n + limit)), then use the same two pointer loop.
Time O(n + limit), space O(limit).
Trade-off: Faster than comparison sorting when limit is small relative to n.


WHY THE RECOMMENDED APPROACH WORKS

Let H be the heaviest and L the lightest remaining person. Case 1: H + L > limit. Everyone weighs at least L, so nobody can share a boat with H, and H rides alone in every solution. Case 2: H + L <= limit. Take any optimal solution. If H and L already share a boat we are done. Otherwise let X be H's partner and Y be L's partner (either may be missing). Rearrange to the boats (H, L) and (X, Y). The boat (H, L) is valid by assumption. The boat (X, Y) is valid because Y <= H gives X + Y <= X + H <= limit, since (H, X) was a valid boat. The number of boats does not increase, so pairing H with L is part of some optimal solution, and the same argument applies to the remaining people.


STEP-BY-STEP THINKING

1. Recognize that a boat carries at most two people.
2. Sort the people.
3. Look at the heaviest person (right pointer).
4. Check whether the lightest (left pointer) fits with them.
5. Count one boat; move right always, and move left only when they shared.
6. Validate with an exact brute force on small inputs.


DRY RUN — DETAILED WALKTHROUGH

people = [3,5,3,4], limit = 5 -> sorted [3,3,4,5]
left=0 (3), right=3 (5): 3+5=8 > 5 -> 5 alone, right=2, boats=1
left=0 (3), right=2 (4): 3+4=7 > 5 -> 4 alone, right=1, boats=2
left=0 (3), right=1 (3): 3+3=6 > 5 -> 3 alone, right=0, boats=3
left=0, right=0: single person -> left <= right so count a boat, boats=4
answer = 4


EDGE CASES TO TEST

- Everyone weighs exactly limit: each person needs their own boat.
- All people very light: pairs fill every boat, n // 2 rounded up.
- Single person.
- Odd number of people.
- Pairs that fit only with the lightest person.


COMMON INTERVIEW MISTAKES

1. Trying to pair the heaviest with the closest lighter person instead of the lightest.
2. Forgetting to count the boat when the pointers meet on a single person.
3. Moving both pointers when the pair does not fit.
4. Not sorting first.


REUSABLE PATTERN TEMPLATE

people.sort()
left, right = 0, len(people) - 1
boats = 0
while left <= right:
    if people[left] + people[right] <= limit:
        left += 1               # the lightest shares the boat
    right -= 1                  # the heaviest always leaves
    boats += 1


COMPLEXITY ANALYSIS

Brute force is exponential. Sorting plus two pointers is O(n log n) time and O(1) extra space. Counting sort plus two pointers is O(n + limit) time and O(limit) space.


INTERVIEW EXPLANATION — SAY THIS OUT LOUD

"Each boat carries at most two people, so I sort the weights and look at the heaviest person. That person needs a boat; if the lightest person fits with them I take both, otherwise the heavy one goes alone, since nobody else would fit either. I move the pointers inward and count boats. The sort makes it O(n log n)."


PATTERN MEMORY

At most two items per container with a weight limit: sort, pair heaviest with lightest, and move the heavy pointer every time.


REVISION CHECKLIST

[ ] Sort first.
[ ] Heaviest always takes a boat.
[ ] Lightest joins only if it fits.
[ ] Use left <= right.
[ ] Mention the exchange argument.


INTERVIEW SOLUTION SELECTION

INTERVIEW BEST SOLUTION: Sort and two pointers. It is optimal and fast; mention counting sort as a micro-optimization.

ADDITIONAL IMPLEMENTATION: An exact brute force (for small inputs) and the counting sort variant are implemented. Random tests confirm the greedy answer equals the exact answer.

"""

import random
from collections import Counter
from bisect import bisect_left, bisect_right


from functools import lru_cache


def num_rescue_boats(people: list[int], limit: int) -> int:
    people = sorted(people)
    left, right, boats = 0, len(people) - 1, 0
    while left <= right:
        if people[left] + people[right] <= limit:
            left += 1
        right -= 1
        boats += 1
    return boats


class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        return num_rescue_boats(people, limit)


def run_tests() -> None:
    assert num_rescue_boats([1, 2], 3) == 1
    assert num_rescue_boats([3, 2, 2, 1], 3) == 3
    assert num_rescue_boats([3, 5, 3, 4], 5) == 4
    assert num_rescue_boats([5, 5, 5], 5) == 3
    assert num_rescue_boats([1], 3) == 1
    assert num_rescue_boats([1, 1, 1, 1], 2) == 2
    print("All Boats to Save People test cases passed.")


# ADDITIONAL APPROACH IMPLEMENTATIONS
def num_rescue_boats_brute_force(people: list[int], limit: int) -> int:
    """Exponential exact search: every person goes alone or with exactly one partner."""
    @lru_cache(maxsize=None)
    def best(group: tuple) -> int:
        if not group:
            return 0
        first, rest = group[0], group[1:]
        answer = 1 + best(rest)                                   # first goes alone
        for k in range(len(rest)):
            if first + rest[k] <= limit:
                answer = min(answer, 1 + best(rest[:k] + rest[k + 1:]))
        return answer

    return best(tuple(sorted(people)))


def num_rescue_boats_counting_sort(people: list[int], limit: int) -> int:
    """O(n + limit): counting sort, then the same two pointers."""
    counts = [0] * (limit + 1)
    for weight in people:
        counts[weight] += 1
    ordered = [w for w in range(1, limit + 1) for _ in range(counts[w])]
    left, right, boats = 0, len(ordered) - 1, 0
    while left <= right:
        if ordered[left] + ordered[right] <= limit:
            left += 1
        right -= 1
        boats += 1
    return boats


def run_additional_tests() -> None:
    rng = random.Random(11)
    for _ in range(300):
        limit = rng.randint(3, 8)
        people = [rng.randint(1, limit) for _ in range(rng.randint(1, 7))]
        exact = num_rescue_boats_brute_force(people, limit)
        assert num_rescue_boats(people, limit) == exact
        assert num_rescue_boats_counting_sort(people, limit) == exact
    print("Brute force, counting sort and two-pointer Boats to Save People approaches passed (300 random tests).")


if __name__ == "__main__":
    run_tests()
    run_additional_tests()
