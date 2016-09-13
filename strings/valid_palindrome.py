"""
Valid Palindrome

Problem: A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters,
it reads the same forward and backward. Alphanumeric characters include letters and numbers.
Given a string s, return true if it is a palindrome, or false otherwise.

Example:
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.

Time Complexity: O(n) - single pass through string
Space Complexity: O(1) - constant space (excluding input)
"""

class Solution:
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        left, right = 0, len(s) - 1

        while left < right:
            # Skip non-alphanumeric characters from left
            while left < right and not s[left].isalnum():
                left += 1

            # Skip non-alphanumeric characters from right
            while left < right and not s[right].isalnum():
                right -= 1

            # Compare characters (case insensitive)
            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    s1 = "A man, a plan, a canal: Panama"
    result1 = solution.isPalindrome(s1)
    print(f"Test 1: s = \"{s1}\"")
    print(f"Result: {result1}")  # Expected: True

    # Test case 2
    s2 = "race a car"
    result2 = solution.isPalindrome(s2)
    print(f"\nTest 2: s = \"{s2}\"")
    print(f"Result: {result2}")  # Expected: False

    # Test case 3
    s3 = " "
    result3 = solution.isPalindrome(s3)
    print(f"\nTest 3: s = \"{s3}\"")
    print(f"Result: {result3}")  # Expected: True
