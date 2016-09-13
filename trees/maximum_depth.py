"""
Maximum Depth of Binary Tree

Problem: Given the root of a binary tree, return its maximum depth.
A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.

Example:
Input: root = [3,9,20,null,null,15,7]
Output: 3

Time Complexity: O(n) - visit each node once
Space Complexity: O(h) - recursion stack, h is tree height
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """
        if not root:
            return 0

        # Recursively find depth of left and right subtrees
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        # Return the maximum depth + 1 for current node
        return max(left_depth, right_depth) + 1

def create_binary_tree(values):
    """Helper function to create binary tree from list of values (level order)"""
    if not values:
        return None

    root = TreeNode(values[0])
    queue = [root]
    i = 1

    while i < len(values):
        current = queue.pop(0)

        # Left child
        if i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        i += 1

        # Right child
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        i += 1

    return root

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    root1 = create_binary_tree([3, 9, 20, None, None, 15, 7])
    result1 = solution.maxDepth(root1)
    print(f"Test 1: Tree = [3,9,20,null,null,15,7]")
    print(f"Result: {result1}")  # Expected: 3

    # Test case 2
    root2 = create_binary_tree([1, None, 2])
    result2 = solution.maxDepth(root2)
    print(f"\nTest 2: Tree = [1,null,2]")
    print(f"Result: {result2}")  # Expected: 2

    # Test case 3
    root3 = create_binary_tree([])
    result3 = solution.maxDepth(root3)
    print(f"\nTest 3: Tree = []")
    print(f"Result: {result3}")  # Expected: 0
