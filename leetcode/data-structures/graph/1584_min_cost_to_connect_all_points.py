"""
LeetCode 1584: Min Cost to Connect All Points
https://leetcode.com/problems/min-cost-to-connect-all-points/

Problem: You are given an array points representing integer coordinates
of some points on a 2D-plane, where points[i] = [xi, yi]. The cost of
connecting two points [xi, yi] and [xj, yj] is the Manhattan distance
between them: |xi - xj| + |yi - yj|. Return the minimum cost to make
all points connected. All points are connected if there is exactly one
simple path between any two points.

Constraints:
- 1 <= points.length <= 1000
- -10^6 <= xi, yi <= 10^6
- All pairs (xi, yi) are distinct

Examples:
- Input: points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
  Output: 20
  Explanation: one optimal connection: (0,0)-(2,2) cost 4,
    (2,2)-(5,2) cost 3, (5,2)-(7,0) cost 4, (2,2)-(3,10) cost 9.

- Input: points = [[3,12],[-2,5],[-4,1]]
  Output: 18

Approach: Prim's MST — O(n^2) array scan over a dense complete graph
- min_dist[i] = cheapest single edge from i into the visited set;
  each round picks the unvisited point with the smallest min_dist,
  adds it to the total, marks visited, then relaxes every unvisited
  point with the Manhattan distance to the new point
- Relaxation uses the edge weight itself, not a path sum (Prim vs
  Dijkstra); d is computed on the fly, so no O(n^2) edge list is built
- Complete graph (n <= 1000 dense) favors array scan over a heap

Time: O(n^2)   Space: O(n)
"""

def min_cost_connect_points(points: list[list[int]]) -> int:
    """
    Return the minimum total cost to connect all points.

    Args:
        points: List of [x, y] coordinates; edge cost between two
            points is the Manhattan distance |dx| + |dy|

    Returns:
        Minimum cost of a spanning tree over all points
    """
    n = len(points)
    min_dist = [float("inf")] * n  # cheapest edge from i into the visited set
    min_dist[0] = 0  # start at point 0
    visited: list[bool] = [False] * n
    total = 0

    for _ in range(n):
        # pick the unvisited point with the cheapest crossing edge
        v = -1
        for i in range(n):
            if not visited[i] and (v == -1 or min_dist[i] < min_dist[v]):
                v = i
        visited[v] = True
        total += min_dist[v]

        # relax: update every unvisited point's cheapest edge into the set
        xv, yv = points[v]
        for u in range(n):
            if not visited[u]:
                xu, yu = points[u]
                d = abs(xv - xu) + abs(yv - yu)
                if d < min_dist[u]:
                    min_dist[u] = d

    return total  # pyright: ignore[reportReturnType]


if __name__ == "__main__":
    # Example 1: five points
    assert min_cost_connect_points([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]) == 20, (
        f"Example 1: got {min_cost_connect_points([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]])}"
    )

    # Example 2: negatives
    assert min_cost_connect_points([[3, 12], [-2, 5], [-4, 1]]) == 18, (
        f"Example 2: got {min_cost_connect_points([[3, 12], [-2, 5], [-4, 1]])}"
    )

    # Edge: single point — already connected, zero cost
    assert min_cost_connect_points([[0, 0]]) == 0, "Single point"

    # Edge: two points — Manhattan distance is the only edge
    assert min_cost_connect_points([[0, 0], [3, 4]]) == 7, "Two points"

    # Edge: collinear points — connect the chain, not the far pair
    assert min_cost_connect_points([[0, 0], [1, 0], [2, 0], [3, 0]]) == 3, (
        f"Collinear: got {min_cost_connect_points([[0, 0], [1, 0], [2, 0], [3, 0]])}"
    )

    print("All tests passed.")


# solved: 2026-12-30, medium, 45min, Min Cost to Connect All Points
