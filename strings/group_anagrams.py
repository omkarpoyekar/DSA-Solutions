"""
Group Anagrams

Problem: Given an array of strings strs, group the anagrams together. You can return the answer in any order.
An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase,
typically using all the original letters exactly once.

Example:
Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
Explanation:
- There is no string in strs that can be rearranged to form "bat".
- The strings "nat" and "tan" are anagrams as they can be rearranged to form each other.
- The strings "ate", "eat", and "tea" are anagrams as they can be rearranged to form each other.

Time Complexity: O(n * k log k) - n strings, k average string length
Space Complexity: O(n * k) - hash map storage
"""

class Solution:
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        anagram_map = {}

        for s in strs:
            # Sort the string to create a key
            sorted_s = ''.join(sorted(s))

            # Group strings with same sorted version
            if sorted_s not in anagram_map:
                anagram_map[sorted_s] = []
            anagram_map[sorted_s].append(s)

        return list(anagram_map.values())

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    strs1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
    result1 = solution.groupAnagrams(strs1)
    print(f"Test 1: strs = {strs1}")
    print(f"Result: {result1}")
    # Expected: [["bat"],["nat","tan"],["ate","eat","tea"]]

    # Test case 2
    strs2 = [""]
    result2 = solution.groupAnagrams(strs2)
    print(f"\nTest 2: strs = {strs2}")
    print(f"Result: {result2}")  # Expected: [[""]]

    # Test case 3
    strs3 = ["a"]
    result3 = solution.groupAnagrams(strs3)
    print(f"\nTest 3: strs = {strs3}")
    print(f"Result: {result3}")  # Expected: [["a"]]
