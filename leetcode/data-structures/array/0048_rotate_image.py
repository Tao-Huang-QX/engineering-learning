"""
LeetCode 48: Rotate Image
https://leetcode.com/problems/rotate-image/

Problem: You are given an n x n 2D matrix representing an image, rotate
the image by 90 degrees (clockwise). You have to rotate the image
in-place, which means you have to modify the input 2D matrix directly.
Do NOT allocate another 2D matrix and do the rotation.

Constraints:
- n == matrix.length == matrix[i].length
- 1 <= n <= 20
- -1000 <= matrix[i][j] <= 1000

Examples:
- Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
  Output: [[7,4,1],[8,5,2],[9,6,3]]

- Input: matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
  Output: [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]

Approach: Rotate 90° clockwise = transpose, then reverse each row
- Transpose swaps matrix[r][c] with matrix[c][r] for r < c — each
  off-diagonal pair once, diagonal untouched
- Reversing every row reflects across the vertical axis; transpose
  then row-reverse is exactly the 90° clockwise rotation
- All swaps in place, no second matrix

Time: O(n^2)   Space: O(1)
"""


def rotate(matrix: list[list[int]]) -> None:
    """
    Rotate the n x n matrix 90 degrees clockwise in place.

    Args:
        matrix: Square 2D matrix to rotate

    Returns:
        None (modifies matrix in place)
    """
    n = len(matrix)
    # 1. Transpose: swap across the main diagonal (upper triangle only —
    #    r < c — so each pair is swapped exactly once)
    for r in range(n):
        for c in range(n):
            if r < c:
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]

    # 2. Reverse each row — transpose then row-reverse is a 90° CW rotation
    for r in range(n):
        matrix[r].reverse()


if __name__ == "__main__":
    # Example 1: 3x3
    matrix1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    rotate(matrix1)
    assert matrix1 == [[7, 4, 1], [8, 5, 2], [9, 6, 3]], f"Example 1: got {matrix1}"

    # Example 2: 4x4
    matrix2 = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
    rotate(matrix2)
    assert matrix2 == [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]], (
        f"Example 2: got {matrix2}"
    )

    # Edge: 1x1 — rotation is a no-op
    matrix3 = [[42]]
    rotate(matrix3)
    assert matrix3 == [[42]], f"1x1: got {matrix3}"

    # Edge: 2x2
    matrix4 = [[1, 2], [3, 4]]
    rotate(matrix4)
    assert matrix4 == [[3, 1], [4, 2]], f"2x2: got {matrix4}"

    # Property: four rotations restore the original
    matrix5 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    original = [row[:] for row in matrix5]
    for _ in range(4):
        rotate(matrix5)
    assert matrix5 == original, f"4x rotation should restore: got {matrix5}"

    # Property: every element's value set is preserved
    matrix6 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    before = sorted(v for row in matrix6 for v in row)
    rotate(matrix6)
    after = sorted(v for row in matrix6 for v in row)
    assert before == after, "rotation must preserve the multiset of values"

    print("All tests passed.")


# solved: 2026-12-24, medium, 35min, Rotate Image
