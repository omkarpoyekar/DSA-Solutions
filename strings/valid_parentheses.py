"""
Valid Parentheses

Problem: Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.
An input string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.

Example:
Input: s = "()"
Output: true

Time Complexity: O(n) - single pass through string
Space Complexity: O(n) - stack storage
"""

class Solution:
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack = []
        bracket_map = {')': '(', '}': '{', ']': '['}

        for char in s:
            if char in bracket_map:
                # Closing bracket
                if not stack:
                    return False
                top_element = stack.pop()
                if bracket_map[char] != top_element:
                    return False
            else:
                # Opening bracket
                stack.append(char)

        return not stack  # Stack should be empty for valid parentheses

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    s1 = "()"
    result1 = solution.isValid(s1)
    print(f"Test 1: s = \"{s1}\"")
    print(f"Result: {result1}")  # Expected: True

    # Test case 2
    s2 = "()[]{}"
    result2 = solution.isValid(s2)
    print(f"\nTest 2: s = \"{s2}\"")
    print(f"Result: {result2}")  # Expected: True

    # Test case 3
    s3 = "(]"
    result3 = solution.isValid(s3)
    print(f"\nTest 3: s = \"{s3}\"")
    print(f"Result: {result3}")  # Expected: False

    # Test case 4
    s4 = "([)]"
    result4 = solution.isValid(s4)
    print(f"\nTest 4: s = \"{s4}\"")
    print(f"Result: {result4}")  # Expected: False

    # Test case 5
    s5 = "{[]}"
    result5 = solution.isValid(s5)
    print(f"\nTest 5: s = \"{s5}\"")
    print(f"Result: {result5}")  # Expected: True
