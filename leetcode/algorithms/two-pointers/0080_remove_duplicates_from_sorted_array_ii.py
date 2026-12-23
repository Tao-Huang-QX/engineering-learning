"""
LeetCode 80: Remove Duplicates from Sorted Array II
https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/

Problem: Given an integer array nums sorted in non-decreasing order,
remove some duplicates in-place such that each unique element appears
at most twice. The relative order of the elements should be kept the
same. Return k, the number of elements left after placing the final
result in the first k slots of nums. Do not allocate extra space for
another array — modify nums in-place with O(1) extra memory.

Constraints:
- 1 <= nums.length <= 3 * 10^4
- -10^4 <= nums[i] <= 10^4
- nums is sorted in non-decreasing order

Examples:
- Input: nums = [1,1,1,2,2,3]
  Output: 5, nums = [1,1,2,2,3,_]

- Input: nums = [0,0,1,1,1,1,2,3,3]
  Output: 7, nums = [0,0,1,1,2,3,3,_,_]

Approach: Read/write two pointers with a two-slot lookback
- Writer w advances only on acceptance; its prefix is the compressed
  result. Reader r scans every element once, unconditionally
- Accept iff w < 2 or nums[r] != nums[w - 2]: sorted input means the
  kept duplicates sit at the written prefix's tail, so the slot two
  kept positions back answers "already two copies kept?"
- w <= r always — a write never clobbers unread data; nums[w-2] reads
  from the written prefix, never the stale middle

Time: O(n)   Space: O(1)
"""


def remove_duplicates(nums: list[int]) -> int:
    """
    Keep at most two of each value in place; return the new length.

    Args:
        nums: Sorted (non-decreasing) integer array

    Returns:
        k: the first k positions of nums hold the result with each
        value appearing at most twice, order preserved
    """
    w = 0
    for r in range(len(nums)):
        if w < 2 or nums[r] != nums[w - 2]:
            nums[w] = nums[r]
            w += 1
    return w


if __name__ == "__main__":
    # Example 1: triples collapse to pairs
    nums1 = [1, 1, 1, 2, 2, 3]
    assert remove_duplicates(nums1) == 5 and nums1[:5] == [1, 1, 2, 2, 3], (
        f"Example 1: got {remove_duplicates(nums1)}, prefix {nums1[:5]}"
    )

    # Example 2: long run of ones, then pairs
    nums2 = [0, 0, 1, 1, 1, 1, 2, 3, 3]
    assert remove_duplicates(nums2) == 7 and nums2[:7] == [0, 0, 1, 1, 2, 3, 3], (
        f"Example 2: got {remove_duplicates(nums2)}, prefix {nums2[:7]}"
    )

    # Edge: single element
    assert remove_duplicates([1]) == 1, "Single"

    # Edge: pair is untouched
    nums3 = [1, 2]
    assert remove_duplicates(nums3) == 2 and nums3[:2] == [1, 2], "Pair"

    # Edge: all identical — keep exactly two
    nums4 = [1, 1, 1, 1, 1]
    assert remove_duplicates(nums4) == 2 and nums4[:2] == [1, 1], (
        f"All same: got {remove_duplicates(nums4)}, prefix {nums4[:2]}"
    )

    # Edge: negatives and mixed counts — each value keeps at most two
    nums5 = [-5, -5, -5, -5, 0, 0, 7, 7, 7]
    assert remove_duplicates(nums5) == 6 and nums5[:6] == [-5, -5, 0, 0, 7, 7], (
        f"Mixed: got {remove_duplicates(nums5)}, prefix {nums5[:6]}"
    )

    print("All tests passed.")


# solved: 2026-12-23, medium, 30min, Remove Duplicates from Sorted Array II
