"""
String to Integer (atoi)

Problem: Implement the myAtoi(string s) function, which converts a string to a 32-bit signed integer (similar to C/C++'s atoi function).
The algorithm for myAtoi(string s) is as follows:
1. Read in and ignore any leading whitespace.
2. Check if the next character (if not already at the end of the string) is '-' or '+'. Read this character in if it is either.
   This determines if the final result is negative or positive respectively. Assume the result is positive if neither is present.
3. Read in next the characters until the next non-digit character or the end of the input is reached. The rest of the string is ignored.
4. Convert these digits into an integer (i.e. "123" -> 123, "0032" -> 32). If no digits were read, then the integer is 0.
   Change the sign as necessary (from step 2).
5. If the integer is out of the 32-bit signed integer range [-2^31, 2^31 - 1], then clamp the integer so that it remains in the range.
   Specifically, integers less than -2^31 should be clamped to -2^31, and integers greater than 2^31 - 1 should be clamped to 2^31 - 1.
6. Return the integer as the final result.

Example:
Input: s = "42"
Output: 42

Time Complexity: O(n) - single pass through string
Space Complexity: O(1) - constant space
"""

class Solution:
    def myAtoi(self, s):
        """
        :type s: str
        :rtype: int
        """
        INT_MAX = 2**31 - 1
        INT_MIN = -2**31

        i = 0
        n = len(s)

        # Step 1: Skip leading whitespace
        while i < n and s[i] == ' ':
            i += 1

        # Step 2: Check sign
        sign = 1
        if i < n and (s[i] == '+' or s[i] == '-'):
            if s[i] == '-':
                sign = -1
            i += 1

        # Step 3: Read digits
        result = 0
        while i < n and s[i].isdigit():
            digit = int(s[i])

            # Step 5: Check for overflow before adding digit
            if result > (INT_MAX - digit) // 10:
                return INT_MAX if sign == 1 else INT_MIN

            result = result * 10 + digit
            i += 1

        # Step 4 & 6: Apply sign and return
        return sign * result

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    s1 = "42"
    result1 = solution.myAtoi(s1)
    print(f"Test 1: s = \"{s1}\"")
    print(f"Result: {result1}")  # Expected: 42

    # Test case 2
    s2 = "   -042"
    result2 = solution.myAtoi(s2)
    print(f"\nTest 2: s = \"{s2}\"")
    print(f"Result: {result2}")  # Expected: -42

    # Test case 3
    s3 = "1337c0d3"
    result3 = solution.myAtoi(s3)
    print(f"\nTest 3: s = \"{s3}\"")
    print(f"Result: {result3}")  # Expected: 1337

    # Test case 4
    s4 = "0-1"
    result4 = solution.myAtoi(s4)
    print(f"\nTest 4: s = \"{s4}\"")
    print(f"Result: {result4}")  # Expected: 0

    # Test case 5
    s5 = "words and 987"
    result5 = solution.myAtoi(s5)
    print(f"\nTest 5: s = \"{s5}\"")
    print(f"Result: {result5}")  # Expected: 0
