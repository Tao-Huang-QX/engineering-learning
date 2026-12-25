"""
LeetCode 103: Binary Tree Zigzag Level Order Traversal
https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/

Problem: Given the root of a binary tree, return the zigzag level order
traversal of its nodes' values (i.e., from left to right, then right to
left for the next level and alternate between).

Constraints:
- The number of nodes in the tree is in the range [0, 2000]
- -100 <= Node.val <= 100

Examples:
- Input: root = [3,9,20,null,null,15,7]
  Output: [[3],[20,9],[15,7]]

- Input: root = [1]
  Output: [[1]]

- Input: root = []
  Output: []

Approach: BFS with deque; reverse odd levels
- Snapshot len(queue) per level — that many popleft()s drain exactly
  one level while enqueueing the next
- A depth counter tracks parity: odd-depth levels get their collected
  values reversed; even depths stay left-to-right

Time: O(n)   Space: O(n) — queue holds up to one level
"""

from collections import deque


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
    ):
        self.val = val
        self.left = left
        self.right = right


def zigzag_level_order(root: TreeNode | None) -> list[list[int]]:
    """
    Return the zigzag level order traversal of the binary tree.

    Args:
        root: Root of the binary tree (may be None)

    Returns:
        List of levels; even depths left-to-right, odd depths right-to-left
    """
    if not root:
        return []

    result: list[list[int]] = []
    queue: deque[TreeNode] = deque([root])
    depth = 0
    while queue:
        level: list[int] = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        # odd depths are right-to-left: reverse the collected
        if depth % 2 == 1:
            level.reverse()
        depth += 1

        result.append(level)

    return result


if __name__ == "__main__":

    def build(values: list[int | None]) -> TreeNode | None:
        """Build a tree from a LeetCode-style level-order list."""
        if not values:
            return None
        root = TreeNode(values[0])  # pyright: ignore[reportArgumentType]
        queue = deque([root])
        i = 1
        while queue and i < len(values):
            node = queue.popleft()
            if values[i] is not None:
                node.left = TreeNode(values[i])  # pyright: ignore[reportArgumentType]
                queue.append(node.left)
            i += 1
            if i < len(values):
                if values[i] is not None:
                    node.right = TreeNode(values[i])  # pyright: ignore[reportArgumentType]
                    queue.append(node.right)
                i += 1
        return root

    # Example 1: level 1 reversed
    assert zigzag_level_order(build([3, 9, 20, None, None, 15, 7])) == [[3], [20, 9], [15, 7]], (
        f"Example 1: got {zigzag_level_order(build([3, 9, 20, None, None, 15, 7]))}"
    )

    # Example 2: single node
    assert zigzag_level_order(build([1])) == [[1]], "Example 2"

    # Example 3: empty tree
    assert zigzag_level_order(build([])) == [], "Example 3"

    # Edge: four levels — alternation flips on every level
    root = build([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15])
    assert zigzag_level_order(root) == [
        [1],
        [3, 2],
        [4, 5, 6, 7],
        [15, 14, 13, 12, 11, 10, 9, 8],
    ], f"4 levels: got {zigzag_level_order(root)}"

    # Edge: left-skewed chain — one node per level
    assert zigzag_level_order(build([1, 2, None, 3])) == [[1], [2], [3]], "Left skew"

    # Edge: right-skewed chain
    assert zigzag_level_order(build([1, None, 2, None, 3])) == [[1], [2], [3]], "Right skew"

    print("All tests passed.")


# solved: 2026-12-25, medium, 20min, Binary Tree Zigzag Level Order Traversal
