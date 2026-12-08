class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # Keep track of characters in the current window.
        seen = set()

        left = 0
        max_length = 0

        # Move right through the string one character at a time.
        for right in range(len(s)):

            # If the character is repeated, shrink the window from the left.
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            # Add the current character after removing any duplicate.
            seen.add(s[right])

            # Update the longest valid substring found so far.
            max_length = max(max_length, right - left + 1)

        return max_length


# Time Complexity: O(n) because each character is added to and
# removed from the set at most once.
#
# Space Complexity: O(min(n, k)), where k is the number of
# possible distinct characters in the character set.