"""
LeetCode 904: Fruit Into Baskets
https://leetcode.com/problems/fruit-into-baskets/

Problem: You are visiting a farm that has a single row of fruit trees
arranged from left to right. The trees are represented by an integer
array fruits where fruits[i] is the type of fruit the i-th tree
produces. You want to collect as much fruit as possible, following
these rules:
- You have two baskets, and each basket can only hold a single type
  of fruit (no limit on how much fruit a basket can hold)
- Starting from any tree, you must pick exactly one fruit from every
  tree, including the start tree, while moving to the right
- Once you reach a tree whose fruit cannot go into either basket, you
  must stop
Return the maximum number of fruits you can pick.

Constraints:
- 1 <= fruits.length <= 10^5
- 0 <= fruits[i] < fruits.length

Examples:
- Input: fruits = [1,2,1]
  Output: 3
  Explanation: collect all three.

- Input: fruits = [0,1,2,2]
  Output: 3
  Explanation: pick [1,2,2] starting at index 1.

- Input: fruits = [1,2,3,2,2]
  Output: 4
  Explanation: pick [2,3,2,2] starting at index 1.

Approach: Elastic sliding window — at most two distinct fruits
- Grow right; while the window holds > 2 distinct types, evict from
  the left (decrement and delete zero-count keys, so len(counts) is
  the distinct count) until valid again
- Window is valid after every shrink, so right - left + 1 is a real
  candidate; best_len tracks the max across the scan

Time: O(n)   Space: O(1) — the counter holds at most 3 live keys
"""

from collections import Counter


def total_fruit(fruits: list[int]) -> int:
    """
    Return the maximum fruits collectable with two single-type baskets.

    Args:
        fruits: Fruit type produced by each tree in the row

    Returns:
        Length of the longest contiguous subarray containing at most
        two distinct values
    """
    counts = Counter()
    left = best_len = 0
    for right, fruit in enumerate(fruits):
        counts[fruit] += 1
        while len(counts) > 2:  # three types: evict from the left
            outgoing = fruits[left]
            counts[outgoing] -= 1
            if counts[outgoing] == 0:
                del counts[outgoing]
            left += 1
        best_len = max(best_len, right - left + 1)
    return best_len


if __name__ == "__main__":
    # Example 1: two types only — everything fits
    assert total_fruit([1, 2, 1]) == 3, f"Example 1: got {total_fruit([1, 2, 1])}"

    # Example 2: start after the third type
    assert total_fruit([0, 1, 2, 2]) == 3, f"Example 2: got {total_fruit([0, 1, 2, 2])}"

    # Example 3: window slides past the first type
    assert total_fruit([1, 2, 3, 2, 2]) == 4, f"Example 3: got {total_fruit([1, 2, 3, 2, 2])}"

    # Edge: single tree
    assert total_fruit([1]) == 1, f"Single: got {total_fruit([1])}"

    # Edge: all one type
    assert total_fruit([1, 1, 1, 1]) == 4, f"All same: got {total_fruit([1, 1, 1, 1])}"

    # Edge: three distinct alternating — max window is isolated pairs
    assert total_fruit([1, 2, 3, 1, 2, 3]) == 2, (
        f"Alternating: got {total_fruit([1, 2, 3, 1, 2, 3])}"
    )

    # Edge: two types interleaved across the whole array
    assert total_fruit([0, 1, 0, 1, 0, 1]) == 6, (
        f"Interleaved: got {total_fruit([0, 1, 0, 1, 0, 1])}"
    )

    print("All tests passed.")


# solved: 2026-12-23, medium, 30min, Fruit Into Baskets
