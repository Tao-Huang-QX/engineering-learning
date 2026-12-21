"""
LeetCode 442: Find All Duplicates in an Array
https://leetcode.com/problems/find-all-duplicates-in-an-array/

Problem: Given an integer array nums of length n where all the
integers of nums are in the range [1, n] and each integer appears at
most twice, return an array of all the integers that appear twice.
You must write an algorithm that runs in O(n) time and uses only
constant auxiliary space, excluding the space needed to store the
output.

Constraints:
- n == nums.length
- 1 <= n <= 10^5
- 1 <= nums[i] <= n
- Each element in nums appears once or twice

Examples:
- Input: nums = [4,3,2,7,8,2,3,1]
  Output: [2,3]

- Input: nums = [1,1,2,2]
  Output: [1,2]

Approach: In-place sign marking — value v marks home cell v - 1
- Each value's home cell doubles as its visited-set entry: absent a
  separate structure, the cell itself carries the mark.
- First sighting flips nums[v-1] negative. Second sighting finds it
  negative and records v.
- abs(nums[i]) comes first, because an earlier element's mark can flip
  the cell the scan is currently reading.

Time: O(n)   Space: O(1) auxiliary (output excluded)
"""


def find_duplicates(nums: list[int]) -> list[int]:
    """
    Return the integers that appear twice in nums.

    Args:
        nums: Array of length n whose values all lie in [1, n], each
            appearing once or twice

    Returns:
        The values that appear twice, in any order
    """
    duplicates: list[int] = []
    for i in range(len(nums)):
        value = abs(nums[i])  # cell may already be flipped by an earlier sighting
        idx = value - 1
        if nums[idx] < 0:  # index already marked -> this occurrence is the second
            duplicates.append(value)
        else:
            nums[idx] = -nums[idx]  # first sighting: mark the value's home cell
    return duplicates


if __name__ == "__main__":
    # Example 1: mixed singles and duplicates
    result1 = sorted(find_duplicates([4, 3, 2, 7, 8, 2, 3, 1]))
    assert result1 == [2, 3], f"Example 1: got {result1}"

    # Example 2: two adjacent pairs
    result2 = sorted(find_duplicates([1, 1, 2, 2]))
    assert result2 == [1, 2], f"Example 2: got {result2}"

    # Edge: all distinct — no duplicates
    assert find_duplicates([1]) == [], f"Single: got {find_duplicates([1])}"
    assert find_duplicates([1, 2, 3]) == [], f"Distinct: got {find_duplicates([1, 2, 3])}"

    # Edge: duplicate wrapping back to the first position
    result3 = sorted(find_duplicates([2, 1, 2, 1]))
    assert result3 == [1, 2], f"Wrap: got {result3}"

    # Edge: duplicate of the largest value n
    result4 = sorted(find_duplicates([5, 4, 5, 2, 1]))
    assert result4 == [5], f"Largest: got {result4}"

    print("All tests passed.")


# solved: 2026-12-21, medium, 35min, Find All Duplicates in an Array
