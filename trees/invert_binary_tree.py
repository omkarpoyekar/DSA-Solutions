"""
Invert Binary Tree

Problem: Given the root of a binary tree, invert the tree, and return its root.

Example:
Input: root = [4,2,7,1,3,6,9]
Output: [4,7,2,9,6,3,1]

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
    def invertTree(self, root):
        """
        :type root: TreeNode
        :rtype: TreeNode
        """
        if not root:
            return None

        # Swap left and right subtrees
        root.left, root.right = root.right, root.left

        # Recursively invert left and right subtrees
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root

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

def print_tree_level_order(root):
    """Helper function to print tree in level order"""
    if not root:
        return []

    result = []
    queue = [root]

    while queue:
        current = queue.pop(0)
        if current:
            result.append(current.val)
            queue.append(current.left)
            queue.append(current.right)
        else:
            result.append(None)

    # Remove trailing None values
    while result and result[-1] is None:
        result.pop()

    return result

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    root1 = create_binary_tree([4, 2, 7, 1, 3, 6, 9])
    result1 = solution.invertTree(root1)
    print(f"Test 1: Original = [4,2,7,1,3,6,9]")
    print(f"Result: {print_tree_level_order(result1)}")  # Expected: [4,7,2,9,6,3,1]

    # Test case 2
    root2 = create_binary_tree([2, 1, 3])
    result2 = solution.invertTree(root2)
    print(f"\nTest 2: Original = [2,1,3]")
    print(f"Result: {print_tree_level_order(result2)}")  # Expected: [2,3,1]

    # Test case 3
    root3 = create_binary_tree([])
    result3 = solution.invertTree(root3)
    print(f"\nTest 3: Original = []")
    print(f"Result: {print_tree_level_order(result3)}")  # Expected: []
