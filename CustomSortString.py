from collections import Counter

class Solution:
    def customSortString(self, order: str, s: str) -> str:

        # Count how many times each character appears in s.
        count = Counter(s)

        result = []

        # Add characters in the exact order given.
        for char in order:
            result.append(char * count[char])

            # Remove the character because we have already added it.
            count[char] = 0

        # Add any characters that were not mentioned in order.
        for char in count:
            result.append(char * count[char])

        return "".join(result)


# Time Complexity: O(n + m), where n is the length of s
# and m is the length of order.
#
# Space Complexity: O(n) for the frequency map and result.