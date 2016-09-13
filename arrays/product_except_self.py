"""
Product of Array Except Self

Problem: Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i].
The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.
You must write an algorithm that runs in O(n) time and without using the division operation.

Example:
Input: nums = [1,2,3,4]
Output: [24,12,8,6]

Time Complexity: O(n) - two passes through array
Space Complexity: O(1) - output array doesn't count as extra space
"""

class Solution:
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        result = [1] * n

        # First pass: calculate left products
        left_product = 1
        for i in range(n):
            result[i] = left_product
            left_product *= nums[i]

        # Second pass: calculate right products and multiply with left
        right_product = 1
        for i in range(n - 1, -1, -1):
            result[i] *= right_product
            right_product *= nums[i]

        return result

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    nums1 = [1, 2, 3, 4]
    result1 = solution.productExceptSelf(nums1)
    print(f"Test 1: nums = {nums1}")
    print(f"Result: {result1}")  # Expected: [24,12,8,6]

    # Test case 2
    nums2 = [-1, 1, 0, -3, 3]
    result2 = solution.productExceptSelf(nums2)
    print(f"\nTest 2: nums = {nums2}")
    print(f"Result: {result2}")  # Expected: [0,0,9,0,0]

    # Test case 3
    nums3 = [2, 3]
    result3 = solution.productExceptSelf(nums3)
    print(f"\nTest 3: nums = {nums3}")
    print(f"Result: {result3}")  # Expected: [3,2]
