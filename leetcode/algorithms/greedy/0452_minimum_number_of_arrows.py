"""
LeetCode 452: Minimum Number of Arrows to Burst Balloons
https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/

Problem: There are spherical balloons taped onto a flat wall
representing the XY-plane. The balloons are a 2D integer array points
where points[i] = [xstart, xend] denotes a balloon whose horizontal
diameter stretches between xstart and xend. An arrow shot vertically
at position x bursts a balloon if xstart <= x <= xend. There is no
limit to the number of arrows, and an arrow once shot travels up
infinitely. Return the minimum number of arrows that must be shot to
burst all balloons.

Constraints:
- 1 <= points.length <= 10^5
- points[i].length == 2
- -2^31 <= xstart < xend <= 2^31 - 1

Examples:
- Input: points = [[10,16],[2,8],[1,6],[7,12]]
  Output: 2
  Explanation: shoot at x = 6 (bursts [2,8] and [1,6]) and at
    x = 11 (bursts [7,12] and [10,16]).

- Input: points = [[1,2],[3,4],[5,6],[7,8]]
  Output: 4

- Input: points = [[1,2],[2,3],[3,4],[4,5]]
  Output: 2

Approach: Sort by start + running overlap right edge
- Track reach = right edge of the current overlap group; a balloon with
  start <= reach still shares a point with the group (touching counts —
  strict > is the new-arrow test), so the group's overlap shrinks to
  min(reach, end)
- start > reach: the arrow committed at the old reach has provably hit
  every member — fire a new one and seed reach with this balloon's end
- Pure comparisons: no midpoint arithmetic, safe across the full +-2^31
  coordinate range

Time: O(n log n) sort   Space: O(1)
"""


def find_min_arrows(points: list[list[int]]) -> int:
    """
    Return the minimum number of arrows to burst every balloon.

    Args:
        points: Each [xstart, xend] is a balloon's horizontal span;
            touching endpoints (xstart == previous xend) count as
            overlapping

    Returns:
        Minimum number of vertical arrow shots
    """
    points.sort()
    result = 1
    reach = points[0][1]  # right edge of the current overlap group

    for s, e in points[1:]:
        if s > reach:  # escape the group
            result += 1
            reach = e
        else:  # still inside: shrink the shared overlap
            reach = min(reach, e)

    return result


if __name__ == "__main__":
    # Example 1: two groups overlap internally
    assert find_min_arrows([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2, "Example 1"

    # Example 2: fully disjoint — one arrow each
    assert find_min_arrows([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4, "Example 2"

    # Example 3: chain of touching spans
    assert find_min_arrows([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2, "Example 3"

    # Edge: single balloon
    assert find_min_arrows([[5, 10]]) == 1, "Single"

    # Edge: touching endpoints share an arrow
    assert find_min_arrows([[1, 2], [2, 3]]) == 1, "Touching"

    # Edge: negative coordinates
    assert find_min_arrows([[-10, -5], [-7, -2]]) == 1, "Negatives"

    print("All tests passed.")


# solved: 2026-12-14, medium, 30min, Minimum Number of Arrows to Burst Balloons
