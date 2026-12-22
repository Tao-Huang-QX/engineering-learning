"""
LeetCode 303: Range Sum Query - Immutable
https://leetcode.com/problems/range-sum-query-immutable/

Problem: Given an integer array nums, handle multiple queries of the
following type: calculate the sum of the elements of nums between
indices left and right inclusive where left <= right. Implement the
NumArray class:
- NumArray(int[] nums) initializes the object with the integer array
  nums
- int sumRange(int left, int right) returns the sum of the elements of
  nums between indices left and right inclusive

Constraints:
- 1 <= nums.length <= 10^4
- -10^5 <= nums[i] <= 10^5
- 0 <= left <= right < nums.length
- At most 10^4 calls will be made to sumRange

Examples:
- Input:
  ["NumArray", "sumRange", "sumRange", "sumRange"]
  [[[-2, 0, 3, -5, 2, -1]], [0, 2], [2, 5], [0, 5]]
  Output: [null, 1, -1, -3]
  Explanation:
  NumArray numArray = new NumArray([-2, 0, 3, -5, 2, -1]);
  numArray.sumRange(0, 2); // return (-2) + 0 + 3 = 1
  numArray.sumRange(2, 5); // return 3 + (-5) + 2 + (-1) = -1
  numArray.sumRange(0, 5); // return (-2) + 0 + 3 + (-5) + 2 + (-1) = -3

Approach: Prefix sums precomputed once in the constructor
- prefix_sums[i] = sum of the first i elements, leading zero makes the
  length n + 1 — queries never special-case left == 0
- sum_range(left, right) = prefix_sums[right + 1] - prefix_sums[left] —
  O(1) per query after O(n) setup; immutable input is what licenses the
  one-time precompute

Time: O(n) build, O(1) per query   Space: O(n)
"""


class NumArray:
    def __init__(self, nums: list[int]):
        """
        Initialize the object with the integer array nums.

        Args:
            nums: Array of integers to answer range sums over
        """
        self.prefix_sums: list[int] = [0] * (len(nums) + 1)
        running = 0
        for i, num in enumerate(nums, start=1):
            running += num
            self.prefix_sums[i] = running

    def sum_range(self, left: int, right: int) -> int:
        """
        Return the sum of nums between indices left and right inclusive.

        Args:
            left: Left boundary index, inclusive
            right: Right boundary index, inclusive (left <= right)

        Returns:
            Sum of nums[left..right]
        """
        return self.prefix_sums[right + 1] - self.prefix_sums[left]


if __name__ == "__main__":
    # Example: three queries after one construction
    num_array = NumArray([-2, 0, 3, -5, 2, -1])
    assert num_array.sum_range(0, 2) == 1, f"[0,2]: got {num_array.sum_range(0, 2)}"
    assert num_array.sum_range(2, 5) == -1, f"[2,5]: got {num_array.sum_range(2, 5)}"
    assert num_array.sum_range(0, 5) == -3, f"[0,5]: got {num_array.sum_range(0, 5)}"

    # Edge: single-element array — only query is [0, 0]
    single = NumArray([5])
    assert single.sum_range(0, 0) == 5, f"Single: got {single.sum_range(0, 0)}"

    # Edge: single-index range mid-array
    mid = NumArray([1, 2, 3, 4])
    assert mid.sum_range(2, 2) == 3, f"Mid: got {mid.sum_range(2, 2)}"

    # Edge: negative values — sums can be negative
    negs = NumArray([-5, -2, -3])
    assert negs.sum_range(0, 1) == -7, f"Negs: got {negs.sum_range(0, 1)}"

    # Edge: full-range query equals the total
    assert mid.sum_range(0, 3) == 10, f"Full: got {mid.sum_range(0, 3)}"

    print("All tests passed.")


# solved: 2026-12-22, easy, 15min, Range Sum Query - Immutable
