"""
Contains Duplicate

Problem: Given an integer array nums, return true if any value appears at least twice in the array,
and return false if every element is distinct.

Example:
Input: nums = [1,2,3,1]
Output: true

Time Complexity: O(n) - single pass through array
Space Complexity: O(n) - hash set storage
"""

class Solution:
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    nums1 = [1, 2, 3, 1]
    result1 = solution.containsDuplicate(nums1)
    print(f"Test 1: nums = {nums1}")
    print(f"Result: {result1}")  # Expected: True

    # Test case 2
    nums2 = [1, 2, 3, 4]
    result2 = solution.containsDuplicate(nums2)
    print(f"\nTest 2: nums = {nums2}")
    print(f"Result: {result2}")  # Expected: False

    # Test case 3
    nums3 = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]
    result3 = solution.containsDuplicate(nums3)
    print(f"\nTest 3: nums = {nums3}")
    print(f"Result: {result3}")  # Expected: True
