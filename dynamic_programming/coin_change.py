"""
Coin Change

Problem: You are given an integer array coins representing coins of different denominations and an integer amount representing a total amount of money.
Return the fewest number of coins that you need to make up that amount. If that amount of money cannot be made up by any combination of the coins, return -1.
You may assume that you have an infinite number of each kind of coin.

Example:
Input: coins = [1,2,5], amount = 11
Output: 3
Explanation: 11 = 5 + 5 + 1

Time Complexity: O(amount * len(coins)) - nested loops
Space Complexity: O(amount) - dp array
"""

class Solution:
    def coinChange(self, coins, amount):
        """
        :type coins: List[int]
        :type amount: int
        :rtype: int
        """
        # Initialize dp array with infinity
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0  # Base case: 0 coins needed for amount 0

        # Fill dp array
        for coin in coins:
            for i in range(coin, amount + 1):
                if dp[i - coin] != float('inf'):
                    dp[i] = min(dp[i], dp[i - coin] + 1)

        # Return result
        return dp[amount] if dp[amount] != float('inf') else -1

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    coins1 = [1, 2, 5]
    amount1 = 11
    result1 = solution.coinChange(coins1, amount1)
    print(f"Test 1: coins = {coins1}, amount = {amount1}")
    print(f"Result: {result1}")  # Expected: 3

    # Test case 2
    coins2 = [2]
    amount2 = 3
    result2 = solution.coinChange(coins2, amount2)
    print(f"\nTest 2: coins = {coins2}, amount = {amount2}")
    print(f"Result: {result2}")  # Expected: -1

    # Test case 3
    coins3 = [1]
    amount3 = 0
    result3 = solution.coinChange(coins3, amount3)
    print(f"\nTest 3: coins = {coins3}, amount = {amount3}")
    print(f"Result: {result3}")  # Expected: 0
