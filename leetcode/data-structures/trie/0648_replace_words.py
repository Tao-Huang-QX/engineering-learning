"""
LeetCode 648: Replace Words
https://leetcode.com/problems/replace-words/

Problem: In English, a root can be followed by a successor word to
form a longer word — e.g. root "an" + successor "other" forms
"another". Given a dictionary of roots and a sentence of words
separated by spaces, replace every successor in the sentence with the
root that forms it. If a successor matches multiple roots, use the
shortest root. Return the sentence after replacement.

Constraints:
- 1 <= dictionary.length <= 1000
- 1 <= dictionary[i].length <= 100
- All dictionary[i] and sentence words consist of lowercase letters
- The total number of characters in dictionary and sentence is at
  most 10^6

Examples:
- Input: dictionary = ["cat","bat","rat"],
  sentence = "the cattle was rattled by the battery"
  Output: "the cat was rat by the bat"

- Input: dictionary = ["a","b","c"],
  sentence = "aadsfasf absbs bbab cadsfaff"
  Output: "a a b c"
  Explanation: every word starts with a single-letter root, so each
    word collapses to that root.

Approach: Trie of roots + first-match descent
- Build a trie over the dictionary, marking is_end at each root
- Per word: walk children while they exist; the FIRST is_end met is by
  construction the shortest matching root — swap and stop. Falling off
  the trie leaves the word unchanged
- Regex tokenization keeps the scanner whitespace-proof; the join
  reassembles with single spaces

Time: O(D + S) — every dictionary and sentence char walked once
Space: O(D) trie + O(S) token copy
"""

import re


class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, TrieNode] = {}
        self.is_end = False


def replace_words(dictionary: list[str], sentence: str) -> str:
    """
    Replace successors in the sentence with their shortest root.

    Args:
        dictionary: Root words that can replace longer successors
        sentence: Space-separated words to process

    Returns:
        The sentence with each successor swapped for the shortest
        matching root; words with no matching root are unchanged
    """
    trie = TrieNode()
    for word in dictionary:
        node = trie
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.is_end = True

    words = re.findall(r"[a-z]+", sentence)
    for i, word in enumerate(words):
        prefix = ""
        node = trie
        for c in word:
            if c in node.children:
                prefix += c
                node = node.children[c]
                if node.is_end:
                    words[i] = prefix
                    break
            else:
                break

    return " ".join(words)


if __name__ == "__main__":
    # Example 1: classic successor replacement
    result1 = replace_words(["cat", "bat", "rat"], "the cattle was rattled by the battery")
    expected1 = "the cat was rat by the bat"
    assert result1 == expected1, f"Example 1: got {result1!r}"

    # Example 2: every word starts with a single-letter root
    result2 = replace_words(["a", "b", "c"], "aadsfasf absbs bbab cadsfaff")
    expected2 = "a a b c"
    assert result2 == expected2, f"Example 2: got {result2!r}"

    # Edge: multiple roots match — the shortest wins
    assert replace_words(["catt", "cat"], "cattle") == "cat", (
        f"Shortest root: got {replace_words(['catt', 'cat'], 'cattle')!r}"
    )

    # Edge: root equal to the whole word — matches without successor
    assert replace_words(["cattle"], "cattle") == "cattle", (
        f"Exact word: got {replace_words(['cattle'], 'cattle')!r}"
    )

    print("All tests passed.")


# solved: 2026-12-01, medium, 25min, Replace Words
