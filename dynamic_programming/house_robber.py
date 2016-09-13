"""
House Robber

Problem: You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed,
the only constraint stopping you from robbing each of them is that adjacent houses have security systems connected and
it will automatically contact the police if two adjacent houses were broken into on the same night.
Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.

Example:
Input: nums = [1,2,3,1]
Output: 4
Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3).
Total amount you can rob = 1 + 3 = 4.

Time Complexity: O(n) - single pass through array
Space Complexity: O(1) - constant space
"""

class Solution:
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0
        if len(nums) <= 2:
            return max(nums)

        # Use two variables to track max amount
        # prev2 = max amount up to i-2
        # prev1 = max amount up to i-1
        prev2 = nums[0]
        prev1 = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            current = max(prev1, prev2 + nums[i])
            prev2 = prev1
            prev1 = current

        return prev1

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    nums1 = [1, 2, 3, 1]
    result1 = solution.rob(nums1)
    print(f"Test 1: nums = {nums1}")
    print(f"Result: {result1}")  # Expected: 4

    # Test case 2
    nums2 = [2, 7, 9, 3, 1]
    result2 = solution.rob(nums2)
    print(f"\nTest 2: nums = {nums2}")
    print(f"Result: {result2}")  # Expected: 12

    # Test case 3
    nums3 = [1]
    result3 = solution.rob(nums3)
    print(f"\nTest 3: nums = {nums3}")
    print(f"Result: {result3}")  # Expected: 1

    # Test case 4
    nums4 = [1, 2]
    result4 = solution.rob(nums4)
    print(f"\nTest 4: nums = {nums4}")
    print(f"Result: {result4}")  # Expected: 2
