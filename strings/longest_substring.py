"""
Longest Substring Without Repeating Characters

Problem: Given a string s, find the length of the longest substring without repeating characters.

Example:
Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3.

Time Complexity: O(n) - sliding window with hash set
Space Complexity: O(min(n, m)) - where m is character set size
"""

class Solution:
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        char_set = set()
        left = 0
        max_length = 0

        for right in range(len(s)):
            # If character is already in set, remove characters from left
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1

            # Add current character to set
            char_set.add(s[right])

            # Update max length
            max_length = max(max_length, right - left + 1)

        return max_length

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    s1 = "abcabcbb"
    result1 = solution.lengthOfLongestSubstring(s1)
    print(f"Test 1: s = \"{s1}\"")
    print(f"Result: {result1}")  # Expected: 3

    # Test case 2
    s2 = "bbbbb"
    result2 = solution.lengthOfLongestSubstring(s2)
    print(f"\nTest 2: s = \"{s2}\"")
    print(f"Result: {result2}")  # Expected: 1

    # Test case 3
    s3 = "pwwkew"
    result3 = solution.lengthOfLongestSubstring(s3)
    print(f"\nTest 3: s = \"{s3}\"")
    print(f"Result: {result3}")  # Expected: 3
