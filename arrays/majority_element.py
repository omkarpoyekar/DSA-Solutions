"""
Majority Element

Problem: Given an array nums of size n, return the majority element.
The majority element is the element that appears more than ⌊n / 2⌋ times.
You may assume that the majority element always exists in the array.

Example:
Input: nums = [3,2,3]
Output: 3

Time Complexity: O(n) - single pass through array
Space Complexity: O(1) - constant space
"""

class Solution:
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # Boyer-Moore Voting Algorithm
        candidate = None
        count = 0

        for num in nums:
            if count == 0:
                candidate = num
            count += 1 if num == candidate else -1

        return candidate

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    nums1 = [3, 2, 3]
    result1 = solution.majorityElement(nums1)
    print(f"Test 1: nums = {nums1}")
    print(f"Result: {result1}")  # Expected: 3

    # Test case 2
    nums2 = [2, 2, 1, 1, 1, 2, 2]
    result2 = solution.majorityElement(nums2)
    print(f"\nTest 2: nums = {nums2}")
    print(f"Result: {result2}")  # Expected: 2

    # Test case 3
    nums3 = [1]
    result3 = solution.majorityElement(nums3)
    print(f"\nTest 3: nums = {nums3}")
    print(f"Result: {result3}")  # Expected: 1
