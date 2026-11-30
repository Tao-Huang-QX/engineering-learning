"""
LeetCode 443: String Compression
https://leetcode.com/problems/string-compression/

Problem: Given an array of characters chars, compress it using the
following algorithm: begin with an empty string s. For each group of
consecutive repeating characters in chars: if the group's length is 1,
append the character to s; otherwise, append the character followed by
the group's length. The compressed string must be stored in the input
array chars in place, and group lengths of 10 or longer are split into
their digits. After modifying the input array, return the new length.
You must use only constant extra space.

Cross-reference: string/ (0014) — same problem family, read/write
two-pointer technique placed here.

Constraints:
- 1 <= chars.length <= 2000
- chars[i] is a lowercase English letter, uppercase English letter,
  or digit

Examples:
- Input: chars = ["a","a","b","b","c","c","c"]
  Output: 6   chars becomes ["a","2","b","2","c","3"]

- Input: chars = ["a"]
  Output: 1   chars becomes ["a"]

- Input: chars = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]
  Output: 4   chars becomes ["a","b","1","2"]

Approach: Read/write pointers — scan each run fully, flush once
- r walks a run to its END counting; w then commits the char plus
  str(run) digits (skipped for runs of 1) — str() handles the >= 10
  digit-splitting in the right order
- In-place safe by the invariant w <= r: writes only ever overwrite
  cells already consumed
- One run, one flush — per-element count tracking forces the flush
  logic to exist twice and the copies drift

Time: O(n)   Space: O(1)
"""


def compress(chars: list[str]) -> int:
    """
    Compress runs of repeated characters in place.

    Args:
        chars: Character array of runs to compress

    Returns:
        The new length of chars after in-place compression; each run
        of length 1 stays a single char, longer runs become the char
        followed by their decimal digits
    """
    w, r = 0, 0
    n = len(chars)
    while r < n:
        c = chars[r]
        run = 0
        while r < n and chars[r] == c:  # scan the run to its END first
            r += 1
            run += 1

        chars[w] = c  # commit: char ...
        w += 1
        if run > 1:  # ... then digits, only when run > 1
            for digit in str(run):
                chars[w] = digit
                w += 1

    return w


if __name__ == "__main__":
    # Example 1: alternating runs of 2 and 3
    chars1 = ["a", "a", "b", "b", "c", "c", "c"]
    assert compress(chars1) == 6 and chars1[:6] == ["a", "2", "b", "2", "c", "3"], (
        f"Example 1: len {compress(chars1)}, prefix {chars1[:6]}"
    )

    # Example 2: single character
    chars2 = ["a"]
    assert compress(chars2) == 1 and chars2[:1] == ["a"], (
        f"Example 2: len {compress(chars2)}, prefix {chars2[:1]}"
    )

    # Example 3: two-digit run length splits into digits (a + 12 b's)
    chars3 = list("a" + "b" * 12)
    assert compress(chars3) == 4 and chars3[:4] == ["a", "b", "1", "2"], (
        f"Example 3: len {compress(chars3)}, prefix {chars3[:4]}"
    )

    # Edge: two distinct singles — nothing compresses
    chars4 = ["a", "b"]
    assert compress(chars4) == 2 and chars4[:2] == ["a", "b"], (
        f"Singles: len {compress(chars4)}, prefix {chars4[:2]}"
    )

    # Edge: run of exactly 2 — char plus one digit
    chars5 = ["a", "a"]
    assert compress(chars5) == 2 and chars5[:2] == ["a", "2"], (
        f"Run 2: len {compress(chars5)}, prefix {chars5[:2]}"
    )

    # Edge: digits themselves are compressible characters
    chars6 = list("11115")
    assert compress(chars6) == 3 and chars6[:3] == ["1", "4", "5"], (
        f"Digits: len {compress(chars6)}, prefix {chars6[:3]}"
    )

    print("All tests passed.")


# solved: 2026-11-30, medium, 45min, String Compression
