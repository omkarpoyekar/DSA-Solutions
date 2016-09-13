"""
Edit Distance

Problem: Given two strings word1 and word2, return the minimum number of operations required to convert word1 to word2.
You have the following three operations permitted on a word:
- Insert a character
- Delete a character
- Replace a character

Example:
Input: word1 = "horse", word2 = "ros"
Output: 3
Explanation:
horse -> rorse (replace 'h' with 'r')
rorse -> rose (remove 'r')
rose -> ros (remove 'e')

Time Complexity: O(m * n) - 2D DP table
Space Complexity: O(m * n) - DP table storage
"""

class Solution:
    def minDistance(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: int
        """
        m, n = len(word1), len(word2)

        # Initialize DP table
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # Base cases
        for i in range(m + 1):
            dp[i][0] = i  # Delete all characters from word1
        for j in range(n + 1):
            dp[0][j] = j  # Insert all characters to word1

        # Fill DP table
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    # Characters match, no operation needed
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    # Take minimum of insert, delete, or replace
                    dp[i][j] = min(
                        dp[i - 1][j] + 1,      # Delete
                        dp[i][j - 1] + 1,      # Insert
                        dp[i - 1][j - 1] + 1   # Replace
                    )

        return dp[m][n]

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    word1_1 = "horse"
    word2_1 = "ros"
    result1 = solution.minDistance(word1_1, word2_1)
    print(f"Test 1: word1 = \"{word1_1}\", word2 = \"{word2_1}\"")
    print(f"Result: {result1}")  # Expected: 3

    # Test case 2
    word1_2 = "intention"
    word2_2 = "execution"
    result2 = solution.minDistance(word1_2, word2_2)
    print(f"\nTest 2: word1 = \"{word1_2}\", word2 = \"{word2_2}\"")
    print(f"Result: {result2}")  # Expected: 5

    # Test case 3
    word1_3 = "abc"
    word2_3 = "abc"
    result3 = solution.minDistance(word1_3, word2_3)
    print(f"\nTest 3: word1 = \"{word1_3}\", word2 = \"{word2_3}\"")
    print(f"Result: {result3}")  # Expected: 0

    # Test case 4
    word1_4 = ""
    word2_4 = "a"
    result4 = solution.minDistance(word1_4, word2_4)
    print(f"\nTest 4: word1 = \"{word1_4}\", word2 = \"{word2_4}\"")
    print(f"Result: {result4}")  # Expected: 1
