"""
Find Minimum in Rotated Sorted Array

Problem: Suppose an array of length n sorted in ascending order is rotated between 1 and n times.
For example, the array nums = [0,1,2,4,5,6,7] might become:
- [4,5,6,7,0,1,2] if it was rotated 4 times.
- [0,1,2,4,5,6,7] if it was rotated 7 times.
Notice that rotating an array [a[0], a[1], a[2], ..., a[n-1]] 1 time results in [a[n-1], a[0], a[1], a[2], ..., a[n-2]].
Given the sorted rotated array nums of unique elements, return the minimum element of this array.

Example:
Input: nums = [3,4,5,1,2]
Output: 1
Explanation: The original array was [1,2,3,4,5] rotated 3 times.

Time Complexity: O(log n) - binary search
Space Complexity: O(1) - constant space
"""

class Solution:
    def findMin(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        left, right = 0, len(nums) - 1

        # If array is not rotated
        if nums[left] <= nums[right]:
            return nums[left]

        while left < right:
            mid = left + (right - left) // 2

            # If mid element is greater than right element,
            # minimum is in right half
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                # Minimum is in left half (including mid)
                right = mid

        return nums[left]

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    nums1 = [3, 4, 5, 1, 2]
    result1 = solution.findMin(nums1)
    print(f"Test 1: nums = {nums1}")
    print(f"Result: {result1}")  # Expected: 1

    # Test case 2
    nums2 = [4, 5, 6, 7, 0, 1, 2]
    result2 = solution.findMin(nums2)
    print(f"\nTest 2: nums = {nums2}")
    print(f"Result: {result2}")  # Expected: 0

    # Test case 3
    nums3 = [11, 13, 15, 17]
    result3 = solution.findMin(nums3)
    print(f"\nTest 3: nums = {nums3}")
    print(f"Result: {result3}")  # Expected: 11
