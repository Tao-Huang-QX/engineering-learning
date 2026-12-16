"""
LeetCode 412: Fizz Buzz
https://leetcode.com/problems/fizz-buzz/

Problem: Given an integer n, return a string array answer (1-indexed)
where:
- answer[i] == "FizzBuzz" if i is divisible by 3 and 5
- answer[i] == "Fizz" if i is divisible by 3
- answer[i] == "Buzz" if i is divisible by 5
- answer[i] == i (as a string) if none of the above conditions are true

Constraints:
- 1 <= n <= 10^4

Examples:
- Input: n = 3
  Output: ["1","2","Fizz"]

- Input: n = 5
  Output: ["1","2","Fizz","4","Buzz"]

- Input: n = 15
  Output: ["1","2","Fizz","4","Buzz","Fizz","7","8","Fizz","Buzz",
           "11","Fizz","13","14","FizzBuzz"]

Approach: Priority branch chain over divisibility
- Branch order encodes the rules' priority: the 15-divisible test must
  come before the bare 3 / 5 checks, or "FizzBuzz" can never win
- Labels held as named constants — reorder-proof, no magic indices

Time: O(n)   Space: O(1) beyond the output
"""


def fizz_buzz(n: int) -> list[str]:
    """
    Build the Fizz Buzz answer list for 1 through n.

    Args:
        n: Upper bound of the 1-indexed sequence (at least 1)

    Returns:
        n strings: the number, "Fizz", "Buzz", or "FizzBuzz" per the
        divisibility rules
    """
    result: list[str] = []
    fizz_buzz, fizz, buzz = "FizzBuzz", "Fizz", "Buzz"

    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            result.append(fizz_buzz)
        elif i % 3 == 0:
            result.append(fizz)
        elif i % 5 == 0:
            result.append(buzz)
        else:
            result.append(str(i))

    return result


if __name__ == "__main__":
    # Example 1: ends right before the first FizzBuzz
    assert fizz_buzz(3) == ["1", "2", "Fizz"], f"n=3: got {fizz_buzz(3)}"

    # Example 2: first Buzz
    assert fizz_buzz(5) == ["1", "2", "Fizz", "4", "Buzz"], f"n=5: got {fizz_buzz(5)}"

    # Example 3: full first cycle including FizzBuzz at 15
    assert fizz_buzz(15) == [
        "1",
        "2",
        "Fizz",
        "4",
        "Buzz",
        "Fizz",
        "7",
        "8",
        "Fizz",
        "Buzz",
        "11",
        "Fizz",
        "13",
        "14",
        "FizzBuzz",
    ], f"n=15: got {fizz_buzz(15)}"

    # Edge: minimum size
    assert fizz_buzz(1) == ["1"], f"n=1: got {fizz_buzz(1)}"

    # Edge: FizzBuzz lands at the array's end
    out = fizz_buzz(30)
    assert out[29] == "FizzBuzz", f"n=30 tail: got {out[-1]!r}"
    assert out[8] == "Fizz" and out[9] == "Buzz", f"n=30 spots: {out[8]!r}, {out[9]!r}"

    print("All tests passed.")


# solved: 2026-12-16, easy, 15min, Fizz Buzz
