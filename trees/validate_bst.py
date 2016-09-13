"""
Validate Binary Search Tree

Problem: Given the root of a binary tree, determine if it is a valid binary search tree (BST).
A valid BST is defined as follows:
- The left subtree of a node contains only nodes with keys less than the node's key.
- The right subtree of a node contains only nodes with keys greater than the node's key.
- Both the left and right subtrees must also be binary search trees.

Example:
Input: root = [2,1,3]
Output: true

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
    def isValidBST(self, root):
        """
        :type root: TreeNode
        :rtype: bool
        """
        return self.isValidBSTHelper(root, float('-inf'), float('inf'))

    def isValidBSTHelper(self, node, min_val, max_val):
        """Helper function with min and max bounds"""
        if not node:
            return True

        # Check if current node's value is within bounds
        if node.val <= min_val or node.val >= max_val:
            return False

        # Recursively check left and right subtrees with updated bounds
        return (self.isValidBSTHelper(node.left, min_val, node.val) and
                self.isValidBSTHelper(node.right, node.val, max_val))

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
    root1 = create_binary_tree([2, 1, 3])
    result1 = solution.isValidBST(root1)
    print(f"Test 1: Tree = [2,1,3]")
    print(f"Result: {result1}")  # Expected: True

    # Test case 2
    root2 = create_binary_tree([5, 1, 4, None, None, 3, 6])
    result2 = solution.isValidBST(root2)
    print(f"\nTest 2: Tree = [5,1,4,null,null,3,6]")
    print(f"Result: {result2}")  # Expected: False

    # Test case 3
    root3 = create_binary_tree([1, 1])
    result3 = solution.isValidBST(root3)
    print(f"\nTest 3: Tree = [1,1]")
    print(f"Result: {result3}")  # Expected: False
