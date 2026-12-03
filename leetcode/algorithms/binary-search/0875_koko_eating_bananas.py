"""
LeetCode 875: Koko Eating Bananas
https://leetcode.com/problems/koko-eating-bananas/

Problem: Koko loves to eat bananas. There are n piles of bananas, the
i-th pile has piles[i] bananas, and the guards will return in h hours.
Koko decides her eating speed k (bananas per hour). Each hour she
chooses one pile and eats k bananas from it; if the pile has fewer
than k bananas, she eats the whole pile and does not move to another
pile that hour. Return the minimum integer k such that Koko can finish
all piles within h hours.

Constraints:
- 1 <= piles.length <= 10^4
- piles.length <= h <= 10^9
- 1 <= piles[i] <= 10^9

Examples:
- Input: piles = [3,6,7,11], h = 8
  Output: 4

- Input: piles = [30,11,23,4,20], h = 5
  Output: 30

- Input: piles = [30,11,23,4,20], h = 6
  Output: 23

Approach: Binary search on the answer — bisect the speed, not the input
- Feasibility is monotone in k (faster never costs more hours), so the
  minimal feasible speed has a boundary to bisect
- can_finish sums (pile + s - 1) // s — integer ceiling division; a
  partial pile still costs a full hour (the ceil IS the semantics —
  dropping it undercounts hours and answers low)
- Seed lo = ceil(min(piles) / h), a provable lower bound tight for a
  single pile; hi = max(piles); the wall form converges to the first
  feasible speed

Time: O(n log max(piles))   Space: O(1)
"""


def min_eating_speed(piles: list[int], h: int) -> int:
    """
    Return the minimum bananas-per-hour speed that finishes in h hours.

    Args:
        piles: Banana count per pile
        h: Hours until the guards return (at least the pile count)

    Returns:
        Minimum integer speed k; hour cost of speed k is the sum of
        ceil(pile / k) over all piles
    """

    def can_finish(s: int) -> bool:
        total = 0
        for pile in piles:
            total += (pile + s - 1) // s  # ceiling division, pure int
        return total <= h

    left, right = (min(piles) + h - 1) // h, max(piles)
    while left < right:
        mid = (left + right) // 2
        if can_finish(mid):
            right = mid
        else:
            left = mid + 1

    return left


if __name__ == "__main__":
    # Example 1: moderate slack
    assert min_eating_speed([3, 6, 7, 11], 8) == 4, (
        f"Example 1: got {min_eating_speed([3, 6, 7, 11], 8)}"
    )

    # Example 2: h equals pile count — speed must handle the biggest pile
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30, (
        f"Example 2: got {min_eating_speed([30, 11, 23, 4, 20], 5)}"
    )

    # Example 3: one extra hour of slack
    assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23, (
        f"Example 3: got {min_eating_speed([30, 11, 23, 4, 20], 6)}"
    )

    # Edge: single pile — speed is ceil(pile / h)
    assert min_eating_speed([10], 10) == 1, f"Single slack: got {min_eating_speed([10], 10)}"
    assert min_eating_speed([10], 2) == 5, f"Single tight: got {min_eating_speed([10], 2)}"

    # Edge: h generous relative to the pile count — speed 1 suffices
    assert min_eating_speed([5, 5], 10) == 1, f"Generous h: got {min_eating_speed([5, 5], 10)}"

    # Edge: identical piles
    assert min_eating_speed([5, 5, 5], 3) == 5, f"Identical: got {min_eating_speed([5, 5, 5], 3)}"

    print("All tests passed.")


# solved: 2026-12-03, medium, 30min, Koko Eating Bananas
