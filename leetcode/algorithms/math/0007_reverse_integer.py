"""
LeetCode 7: Reverse Integer
https://leetcode.com/problems/reverse-integer/

Problem: Given a signed 32-bit integer x, return x with its digits
reversed. If reversing x causes the value to go outside the signed
32-bit integer range [-2^31, 2^31 - 1], then return 0.

Assume the environment does not allow you to store 64-bit integers
(signed or unsigned).

Constraints:
- -2^31 <= x <= 2^31 - 1

Examples:
- Input: x = 123
  Output: 321

- Input: x = -123
  Output: -321

- Input: x = 120
  Output: 21           (leading zeros drop)

- Input: x = 0
  Output: 0

Approach: Digit-by-digit build with a pre-commit overflow check
- Pop digits via x % 10 and x //= 10 — reversed order arrives
  naturally; x = 0 needs no branch (the loop simply never runs)
- The no-64-bit premise lives in the pre-check: the signed candidate
  sign * (result * 10 + digit) is range-tested BEFORE committing, so
  result never holds an out-of-range value; bounds are asymmetric
  (-2^31 is legal, its reversal is not)
- Sign peeled once up front; each candidate is re-signed at check time

Time: O(log |x|)   Space: O(1)
"""


def reverse(x: int) -> int:
    """
    Return x's digits reversed, clamped to the signed 32-bit range.

    Args:
        x: Signed 32-bit integer

    Returns:
        The digit-reversed value, or 0 if it overflows the range
        [-2^31, 2^31 - 1]
    """
    sign = 1 if x >= 0 else -1
    x = abs(x)
    result = 0

    while x:
        digit = x % 10
        x //= 10
        if not (-(2**31) <= sign * (result * 10 + digit) <= 2**31 - 1):
            return 0
        result = result * 10 + digit

    return sign * result


if __name__ == "__main__":
    # Official examples
    assert reverse(123) == 321, f"123: got {reverse(123)}"
    assert reverse(-123) == -321, f"-123: got {reverse(-123)}"
    assert reverse(120) == 21, f"120: got {reverse(120)}"
    assert reverse(0) == 0, f"0: got {reverse(0)}"

    # Edge: reversal overflows — return 0
    assert reverse(1534236469) == 0, f"Overflow: got {reverse(1534236469)}"
    assert reverse(-1563847412) == 0, f"Neg overflow: got {reverse(-1563847412)}"

    # Edge: the 32-bit boundaries themselves reverse out of range
    assert reverse(2**31 - 1) == 0, f"INT_MAX: got {reverse(2**31 - 1)}"
    assert reverse(-(2**31)) == 0, f"INT_MIN: got {reverse(-(2**31))}"

    # Edge: reverses to a value still inside the range
    assert reverse(1463847412) == 2147483641, f"In-range: got {reverse(1463847412)}"

    print("All tests passed.")


# solved: 2026-12-15, medium, 30min, Reverse Integer
