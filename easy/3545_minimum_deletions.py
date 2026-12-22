"""
3545. Minimum Deletions for At Most K Distinct Characters
Difficulty: Easy
Topics: Hash Map, Greedy
https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/

Approach:
Count the frequency of each character. Repeatedly remove
the least frequent character until at most k distinct
characters remain.

Time Complexity: O(n + m^2)
Space Complexity: O(m)
n = length of s
m = number of distinct characters in s
"""


class Solution:
    """Solution...
    """
    def min_deletion(self, s: str, k: int) -> int:
        """Return the minimum number of character deletions
        required for s to contain at most k distinct characters.

        >>> Solution().min_deletion("abc", 2)
        1
        >>> Solution().min_deletion("aabb", 2)
        0
        >>> Solution().min_deletion("yyyzz", 1)
        2
        """
        library = {}

        for i in range(len(s)):
            if s[i] not in library:
                library[s[i]] = 1
            else:
                library[s[i]] += 1

        counter = 0

        while k < len(library):
            fewest_letters = min(library, key=library.get)
            counter += library[fewest_letters]
            del library[fewest_letters]

        return counter
