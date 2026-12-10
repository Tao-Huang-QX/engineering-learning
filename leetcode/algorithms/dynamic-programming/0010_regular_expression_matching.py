"""
LeetCode 10: Regular Expression Matching
https://leetcode.com/problems/regular-expression-matching/

Problem: Given an input string s and a pattern p, implement regular
expression matching with support for '.' and '*' where:
- '.' matches any single character
- '*' matches zero or more of the preceding element
The matching should cover the ENTIRE input string (not partial).

Constraints:
- 1 <= s.length <= 20
- 1 <= p.length <= 20
- s contains only lowercase English letters
- p contains only lowercase English letters, '.', and '*'
- Every '*' has a previous valid character to bind to

Examples:
- Input: s = "aa", p = "a"
  Output: false          ('a' does not cover both letters)

- Input: s = "aa", p = "a*"
  Output: true           (repeat 'a' twice)

- Input: s = "ab", p = ".*"
  Output: true           ('.*' = zero or more of any character)

- Input: s = "aab", p = "c*a*b"
  Output: true           (c zero times, a twice, b once)

- Input: s = "mississippi", p = "mis*is*p*."
  Output: false

Approach: 2D DP — dp[i][j] = "s[:i] matches p[:j]"
- Base: dp[0][0] = True; row 0 records which pattern prefixes vanish
  against the empty string — star pairs erase (dp[0][j] = dp[0][j-2]);
  leaving it defaulted lies that no prefix ever vanishes and kills
  c*-style chains
- Plain p[j-1] (letter or dot): consumes one char of each —
  dp[i-1][j-1] and a character match
- Star X*: two independent futures OR'd — vanish (dp[i][j-2]) or
  consume one more (dp[i-1][j] and match); the same-j arm is the
  give-back mechanism for overlaps like a*a on aaa

Time: O(m*n)   Space: O(m*n)
"""


def is_match(s: str, p: str) -> bool:
    """
    Return whether p matches all of s ('.' and '*' semantics).

    Args:
        s: Input string of lowercase letters
        p: Pattern of lowercase letters, '.', and '*' ('*' binds to
           the preceding element and means zero or more of it)

    Returns:
        True if p matches the entire string s
    """
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]

    dp[0][0] = True  # empty matches empty
    for j in range(1, n + 1):  # base row: empty s
        dp[0][j] = dp[0][j - 2] if p[j - 1] == "*" else False

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                zero = dp[i][j - 2]  # X* vanishes
                consume = dp[i - 1][j] and (p[j - 2] == "." or p[j - 2] == s[i - 1])
                dp[i][j] = zero or consume  # star stays hungary
            else:  # letter or "."
                dp[i][j] = dp[i - 1][j - 1] and (p[j - 1] == "." or p[j - 1] == s[i - 1])
    return dp[m][n]


if __name__ == "__main__":
    # Official examples
    assert is_match("aa", "a") is False, f"Ex 1: {is_match('aa', 'a')}"
    assert is_match("aa", "a*") is True, f"Ex 2: {is_match('aa', 'a*')}"
    assert is_match("ab", ".*") is True, f"Ex 3: {is_match('ab', '.*')}"
    assert is_match("aab", "c*a*b") is True, f"Ex 4: {is_match('aab', 'c*a*b')}"
    assert is_match("mississippi", "mis*is*p*.") is False, (
        f"Ex 5: {is_match('mississippi', 'mis*is*p*.')}"
    )

    # Edge: star consuming zero repetitions mid-pattern
    assert is_match("ab", "ab*") is True, f"b-star zero: {is_match('ab', 'ab*')}"
    assert is_match("abbb", "ab*") is True, f"b-star many: {is_match('abbb', 'ab*')}"

    # Edge: dot-star absorbing everything vs not
    assert is_match("abc", ".*c") is True, f"dot-star: {is_match('abc', '.*c')}"
    assert is_match("abc", ".*d") is False, f"dot-star miss: {is_match('abc', '.*d')}"

    # Edge: overlapping star candidates — 'a*a' must satisfy with one a left for the tail
    assert is_match("aaa", "a*a") is True, f"overlap: {is_match('aaa', 'a*a')}"

    print("All tests passed.")


# solved: 2026-12-10, hard, 60min, Regular Expression Matching
