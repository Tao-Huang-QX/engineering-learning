"""
LeetCode 767: Reorganize String
https://leetcode.com/problems/reorganize-string/

Problem: Given a string s, rearrange the characters of s so that any
two adjacent characters are not the same. Return any possible
rearrangement of s, or return "" if not possible.

Constraints:
- 1 <= s.length <= 500
- s consists of lowercase English letters

Examples:
- Input: s = "aab"
  Output: "aba"

- Input: s = "aaab"
  Output: ""

Approach: Frequency-ordered even/odd slot fill
- Feasibility gate: max count <= (n + 1) // 2 — the most frequent char
  needs max - 1 separators from the n - max other characters
- Expand chars most-frequent-first, write into even indices then odd
  (wrap when idx >= len) — evens are exactly (n + 1) // 2 wide, so the
  max char fills evens without wrapping into itself; frequency order
  keeps boundary-straddling counts minimal

Time: O(n)   Space: O(n)
"""

from collections import Counter


def reorganize_string(s: str) -> str:
    """
    Rearrange s so that no two adjacent characters are equal.

    Args:
        s: Input string of lowercase letters

    Returns:
        A valid rearrangement, or "" when none exists
    """
    """
    counts = Counter(s)
    if max(counts.values()) > (len(s) + 1) // 2:
        return ""

    heap = [(-cnt, ch) for ch, cnt in counts.items()]  # max heap
    heapq.heapify(heap)

    result: list[str] = []
    prev_cnt, prev_ch = 0, ""
    while heap:
        cnt, ch = heapq.heappop(heap)
        result.append(ch)
        if prev_cnt < 0:
            heapq.heappush(heap, (prev_cnt, prev_ch))
        prev_cnt, prev_ch = cnt + 1, ch
    return "".join(result)
    """
    counts = Counter(s)
    if max(counts.values()) > (len(s) + 1) // 2:
        return ""

    seq: list[str] = []
    for ch, cnt in counts.most_common():
        seq.extend(ch * cnt)

    result: list[str] = [""] * len(s)
    idx = 0
    for ch in seq:
        result[idx] = ch
        idx += 2
        if idx >= len(s):
            idx = 1
    return "".join(result)


if __name__ == "__main__":

    def valid(original: str, arranged: str) -> bool:
        """Same multiset, same length, no two adjacent equal."""
        if len(arranged) != len(original) or sorted(arranged) != sorted(original):
            return False
        return all(a != b for a, b in zip(arranged, arranged[1:], strict=False))

    # Example 1: "aab" rearranges to "aba" (any valid arrangement)
    result1 = reorganize_string("aab")
    assert valid("aab", result1), f"Example 1: got {result1!r}"

    # Example 2: 'a' outnumbers the rest — impossible
    assert reorganize_string("aaab") == "", f"Example 2: got {reorganize_string('aaab')!r}"

    # Edge: single character is trivially valid
    assert valid("a", reorganize_string("a")), "Single char"

    # Edge: all identical — impossible for length > 1
    assert reorganize_string("aa") == "", "All same"

    # Edge: all unique — any permutation works
    result2 = reorganize_string("abc")
    assert valid("abc", result2), f"Unique: got {result2!r}"

    # Edge: the classic borderline — max count exactly fills even slots
    result3 = reorganize_string("vvvlo")
    assert valid("vvvlo", result3), f"vvvlo: got {result3!r}"

    print("All tests passed.")


# solved: 2026-12-11, medium, 45min, Reorganize String
