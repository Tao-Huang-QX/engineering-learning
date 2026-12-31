"""
LeetCode 41: First Missing Positive
https://leetcode.com/problems/first-missing-positive/

Problem: Given an unsorted integer array nums, return the smallest
positive integer that is not present in nums. You must implement an
algorithm that runs in O(n) time and uses O(1) auxiliary space.

Constraints:
- 1 <= nums.length <= 10^5
- -2^31 <= nums[i] <= 2^31 - 1

Examples:
- Input: nums = [1,2,0]
  Output: 3
  Explanation: 1 and 2 are present; the smallest missing positive is 3.

- Input: nums = [3,4,-1,1]
  Output: 2
  Explanation: 1 is present; 2 is missing.

- Input: nums = [7,8,9,11,12]
  Output: 1
  Explanation: 1 is missing.

Approach: In-place cyclic placement — value v belongs at index v - 1
- Answer is bounded to [1, n + 1]; values <= 0 or > n are noise
- For each i, while nums[i] is in range and its home slot doesn't hold
  it, swap it home (capture home before the swap: Python assigns tuple
  targets left-to-right, so nums[nums[i]-1] would re-read the new value);
  the home != v guard stops duplicate cycles
- Scan: first i where nums[i] != i + 1 gives i + 1, else n + 1; each swap
  fixes at least one value, so total work is O(n)

Time: O(n)   Space: O(1)
"""


def first_missing_positive(nums: list[int]) -> int:
    """
    Return the smallest positive integer not present in nums.

    Args:
        nums: Unsorted integer array, possibly with negatives/duplicates

    Returns:
        The smallest positive integer absent from nums
    """
    n = len(nums)
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            home = nums[i] - 1  # capture BEFORE the swap
            nums[i], nums[home] = nums[home], nums[i]

    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    return n + 1


if __name__ == "__main__":
    # Official examples
    assert first_missing_positive([1, 2, 0]) == 3, (
        f"Example 1: got {first_missing_positive([1, 2, 0])}"
    )
    assert first_missing_positive([3, 4, -1, 1]) == 2, (
        f"Example 2: got {first_missing_positive([3, 4, -1, 1])}"
    )
    assert first_missing_positive([7, 8, 9, 11, 12]) == 1, (
        f"Example 3: got {first_missing_positive([7, 8, 9, 11, 12])}"
    )

    # Edge: single element
    assert first_missing_positive([1]) == 2, "Single 1"
    assert first_missing_positive([2]) == 1, "Single 2"

    # Edge: duplicates — 1 present once, 2 missing
    assert first_missing_positive([1, 1]) == 2, "Duplicate 1"

    # Edge: all positives with no gaps — answer is len + 1
    assert first_missing_positive([1, 2, 3, 4]) == 5, "No gap"

    # Edge: all negatives and zeros — answer is 1
    assert first_missing_positive([-1, -2, 0]) == 1, "All non-positive"

    print("All tests passed.")


# solved: 2026-12-31, hard, 45min, First Missing Positive
