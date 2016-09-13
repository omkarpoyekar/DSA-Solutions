"""
Rotate Array

Problem: Given an array, rotate the array to the right by k steps, where k is non-negative.

Example:
Input: nums = [1,2,3,4,5,6,7], k = 3
Output: [5,6,7,1,2,3,4]
Explanation:
rotate 1 steps to the right: [7,1,2,3,4,5,6]
rotate 2 steps to the right: [6,7,1,2,3,4,5]
rotate 3 steps to the right: [5,6,7,1,2,3,4]

Time Complexity: O(n) - three reversals
Space Complexity: O(1) - in-place rotation
"""

class Solution:
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k % n  # Handle cases where k > n

        # Helper function to reverse array from start to end
        def reverse(start, end):
            while start < end:
                nums[start], nums[end] = nums[end], nums[start]
                start += 1
                end -= 1

        # Step 1: Reverse entire array
        reverse(0, n - 1)
        # Step 2: Reverse first k elements
        reverse(0, k - 1)
        # Step 3: Reverse remaining elements
        reverse(k, n - 1)

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    nums1 = [1, 2, 3, 4, 5, 6, 7]
    k1 = 3
    solution.rotate(nums1, k1)
    print(f"Test 1: nums = [1,2,3,4,5,6,7], k = {k1}")
    print(f"Result: {nums1}")  # Expected: [5,6,7,1,2,3,4]

    # Test case 2
    nums2 = [-1, -100, 3, 99]
    k2 = 2
    solution.rotate(nums2, k2)
    print(f"\nTest 2: nums = [-1,-100,3,99], k = {k2}")
    print(f"Result: {nums2}")  # Expected: [3,99,-1,-100]

    # Test case 3
    nums3 = [1, 2]
    k3 = 3  # k > n, should handle modulo
    solution.rotate(nums3, k3)
    print(f"\nTest 3: nums = [1,2], k = {k3}")
    print(f"Result: {nums3}")  # Expected: [2,1]
