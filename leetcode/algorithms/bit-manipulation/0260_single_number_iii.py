"""
LeetCode 260: Single Number III
https://leetcode.com/problems/single-number-iii/

Problem: Given an integer array nums, in which exactly two elements
appear only once and all the other elements appear exactly twice. Find
the two elements that appear only once. You can return the answer in
any order.

Follow-up: your algorithm should run in linear runtime complexity and
implement only constant extra space.

Constraints:
- 2 <= nums.length <= 3 * 10^4
- -2^31 <= nums[i] <= 2^31 - 1
- Each integer in nums will appear twice, only two integers will
  appear once

Examples:
- Input: nums = [1,2,1,3,2,5]
  Output: [3,5]   ([5, 3] is also a valid answer)

- Input: nums = [-1,0]
  Output: [-1,0]

- Input: nums = [0,1]
  Output: [1,0]

Approach: XOR fold + differing-bit partition
- Fold the whole array: pairs cancel, leaving xor = a ^ b — the
  combined fingerprint of both singletons (nonzero, since they differ)
- bit = xor_res & -xor_res isolates the lowest bit where a and b
  differ: the borrow from -1 dies at that bit and above it -x is x's
  complement, so the AND keeps only the anchor (Python's infinite
  two's complement makes it valid for negative xor too)
- Route each element to accumulator x or y by that bit: pairs are
  bit-identical and never split, the singletons must — each
  accumulator ends holding one singleton

Time: O(n)   Space: O(1)
"""


def single_number(nums: list[int]) -> list[int]:
    """
    Return the two elements that appear exactly once.

    Args:
        nums: Array where every value occurs twice except two singletons

    Returns:
        The two singleton values in any order
    """
    xor_res: int = 0
    for num in nums:
        xor_res ^= num

    bit: int = xor_res & -xor_res  # lowest set bit of any nonzero int, negatives included
    x = y = 0
    for num in nums:
        if num & bit:
            x ^= num
        else:
            y ^= num

    return [x, y]


if __name__ == "__main__":
    # Example 1: order-free — compare as a sorted pair
    result1 = sorted(single_number([1, 2, 1, 3, 2, 5]))
    assert result1 == [3, 5], f"Example 1: got {result1}"

    # Example 2: negatives round-trip
    result2 = sorted(single_number([-1, 0]))
    assert result2 == [-1, 0], f"Example 2: got {result2}"

    # Example 3: zero among the pair
    result3 = sorted(single_number([0, 1]))
    assert result3 == [0, 1], f"Example 3: got {result3}"

    # Edge: negative singleton mixed with a positive one
    result4 = sorted(single_number([-3, -7, 4, -3, 9, 4]))
    assert result4 == [-7, 9], f"Negatives: got {result4}"

    # Edge: singletons share high bits — the partition bit may be any
    # differing bit, result must still split correctly
    result5 = sorted(single_number([5, 7, 5, 7, 2, 3]))
    assert result5 == [2, 3], f"Shared bits: got {result5}"

    # Edge: singletons at the array ends
    result6 = sorted(single_number([9, 1, 1, 8, 8, 6]))
    assert result6 == [6, 9], f"Ends: got {result6}"

    print("All tests passed.")


# solved: 2026-12-04, medium, 45min, Single Number III
