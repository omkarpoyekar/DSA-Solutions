"""
Merge Intervals

Problem: Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals,
and return an array of the non-overlapping intervals that cover all the intervals in the input.

Example:
Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
Explanation: Since intervals [1,3] and [2,6] overlap, merge them into [1,6].

Time Complexity: O(n log n) - sorting dominates
Space Complexity: O(n) - for sorting and result storage
"""

class Solution:
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        if not intervals:
            return []

        # Sort intervals by start time
        intervals.sort(key=lambda x: x[0])

        merged = [intervals[0]]

        for current in intervals[1:]:
            last = merged[-1]

            # If current interval overlaps with last merged interval
            if current[0] <= last[1]:
                # Merge them
                last[1] = max(last[1], current[1])
            else:
                # No overlap, add current interval
                merged.append(current)

        return merged

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    intervals1 = [[1, 3], [2, 6], [8, 10], [15, 18]]
    result1 = solution.merge(intervals1)
    print(f"Test 1: intervals = {intervals1}")
    print(f"Result: {result1}")  # Expected: [[1,6],[8,10],[15,18]]

    # Test case 2
    intervals2 = [[1, 4], [4, 5]]
    result2 = solution.merge(intervals2)
    print(f"\nTest 2: intervals = {intervals2}")
    print(f"Result: {result2}")  # Expected: [[1,5]]

    # Test case 3
    intervals3 = [[1, 4], [0, 4]]
    result3 = solution.merge(intervals3)
    print(f"\nTest 3: intervals = {intervals3}")
    print(f"Result: {result3}")  # Expected: [[0,4]]
