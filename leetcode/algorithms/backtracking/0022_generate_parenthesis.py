"""
LeetCode 22: Generate Parentheses
https://leetcode.com/problems/generate-parentheses/

Problem: Given n pairs of parentheses, write a function to generate
all combinations of well-formed parentheses.

Constraints:
- 1 <= n <= 8

Examples:
- Input: n = 3
  Output: ["((()))","(()())","(())()","()(())","()()()"]

- Input: n = 1
  Output: ["()"]

Approach: Backtracking guarded by two counters
- open_used / closed_used track placed parens; '(' is legal iff
  open_used < n, ')' iff closed_used < open_used — can't close what
  isn't open
- len(path) == 2n is the only completion test: the guards make dead
  ends impossible (remaining closes >= remaining opens at every legal
  state), so nothing is generated and then filtered

Time: O(4^n / sqrt(n)) — the Catalan output bound   Space: O(n) path
"""


def generate_parenthesis(n: int) -> list[str]:
    """
    Return all combinations of n pairs of well-formed parentheses.

    Args:
        n: Number of parenthesis pairs (1 to 8)

    Returns:
        Every balanced string of n opens and n closes, in any order
    """
    result: list[str] = []
    path: list[str] = []

    def backtrack(open_used: int, closed_used: int) -> None:
        if len(path) == 2 * n:
            result.append("".join(path))
            return

        if open_used < n:  # guard 1: room to open
            path.append("(")
            backtrack(open_used + 1, closed_used)
            path.pop()

        if closed_used < open_used:  # guard 2: something to close
            path.append(")")
            backtrack(open_used, closed_used + 1)
            path.pop()

    backtrack(0, 0)
    return result


if __name__ == "__main__":
    # Example 1: five combinations for n = 3 (order-free — compare sorted)
    result1 = sorted(generate_parenthesis(3))
    expected1 = sorted(["((()))", "(()())", "(())()", "()(())", "()()()"])
    assert result1 == expected1, f"Example 1: got {result1}"

    # Example 2: minimum size
    assert sorted(generate_parenthesis(1)) == ["()"], (
        f"Example 2: got {sorted(generate_parenthesis(1))}"
    )

    # Edge: two pairs — nest or concatenate
    result2 = sorted(generate_parenthesis(2))
    assert result2 == sorted(["(())", "()()"]), f"n=2: got {result2}"

    # Property: count follows the Catalan numbers (1, 2, 5, 14, 42)
    catalan = {1: 1, 2: 2, 3: 5, 4: 14, 5: 42}
    for n, count in catalan.items():
        got = generate_parenthesis(n)
        assert len(got) == count, f"n={n}: got {len(got)} strings, want {count}"
        for s in got:
            assert len(s) == 2 * n, f"n={n}: bad length {s!r}"
            balance = 0
            for ch in s:  # well-formed: never dips negative, lands on zero
                balance += 1 if ch == "(" else -1
                assert balance >= 0, f"n={n}: {s!r} closes early"
            assert balance == 0, f"n={n}: {s!r} unbalanced"

    print("All tests passed.")


# solved: 2026-12-02, medium, 25min, Generate Parentheses
