"""
Longest Common Subsequence

Problem: Given two strings text1 and text2, return the length of their longest common subsequence.
A subsequence of a string is a new string generated from the original string with some characters (can be none)
deleted without changing the relative order of the remaining characters.
A common subsequence of two strings is a subsequence that is common to both strings.

Example:
Input: text1 = "abcde", text2 = "ace"
Output: 3
Explanation: The longest common subsequence is "ace" with length 3.

Time Complexity: O(m * n) - 2D DP table
Space Complexity: O(m * n) - DP table storage
"""

class Solution:
    def longestCommonSubsequence(self, text1, text2):
        """
        :type text1: str
        :type text2: str
        :rtype: int
        """
        m, n = len(text1), len(text2)

        # Initialize DP table
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # Fill DP table
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    # Characters match, add 1 to diagonal
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    # Characters don't match, take max from left or top
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        return dp[m][n]

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    text1_1 = "abcde"
    text2_1 = "ace"
    result1 = solution.longestCommonSubsequence(text1_1, text2_1)
    print(f"Test 1: text1 = \"{text1_1}\", text2 = \"{text2_1}\"")
    print(f"Result: {result1}")  # Expected: 3

    # Test case 2
    text1_2 = "abc"
    text2_2 = "abc"
    result2 = solution.longestCommonSubsequence(text1_2, text2_2)
    print(f"\nTest 2: text1 = \"{text1_2}\", text2 = \"{text2_2}\"")
    print(f"Result: {result2}")  # Expected: 3

    # Test case 3
    text1_3 = "abc"
    text2_3 = "def"
    result3 = solution.longestCommonSubsequence(text1_3, text2_3)
    print(f"\nTest 3: text1 = \"{text1_3}\", text2 = \"{text2_3}\"")
    print(f"Result: {result3}")  # Expected: 0
