"""
Climbing Stairs

Problem: You are climbing a staircase. It takes n steps to reach the top.
Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?

Example:
Input: n = 2
Output: 2
Explanation: There are two ways to climb to the top.
1. 1 step + 1 step
2. 2 steps

Time Complexity: O(n) - single pass through array
Space Complexity: O(1) - constant space
"""

class Solution:
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n <= 2:
            return n

        # Dynamic programming approach
        # dp[i] = number of ways to reach step i
        # dp[i] = dp[i-1] + dp[i-2]

        # Use two variables to save space
        prev2 = 1  # ways to reach step 1
        prev1 = 2  # ways to reach step 2

        for i in range(3, n + 1):
            current = prev1 + prev2
            prev2 = prev1
            prev1 = current

        return prev1

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    n1 = 2
    result1 = solution.climbStairs(n1)
    print(f"Test 1: n = {n1}")
    print(f"Result: {result1}")  # Expected: 2

    # Test case 2
    n2 = 3
    result2 = solution.climbStairs(n2)
    print(f"\nTest 2: n = {n2}")
    print(f"Result: {result2}")  # Expected: 3

    # Test case 3
    n3 = 4
    result3 = solution.climbStairs(n3)
    print(f"\nTest 3: n = {n3}")
    print(f"Result: {result3}")  # Expected: 5

    # Test case 4
    n4 = 1
    result4 = solution.climbStairs(n4)
    print(f"\nTest 4: n = {n4}")
    print(f"Result: {result4}")  # Expected: 1
