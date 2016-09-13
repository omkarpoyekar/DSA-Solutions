"""
Same Tree

Problem: Given the roots of two binary trees p and q, write a function to check if they are the same or not.
Two binary trees are considered the same if they are structurally identical, and the nodes have the same value.

Example:
Input: p = [1,2,3], q = [1,2,3]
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
    def isSameTree(self, p, q):
        """
        :type p: TreeNode
        :type q: TreeNode
        :rtype: bool
        """
        # Both trees are empty
        if not p and not q:
            return True

        # One tree is empty, the other is not
        if not p or not q:
            return False

        # Values don't match
        if p.val != q.val:
            return False

        # Recursively check left and right subtrees
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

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
    p1 = create_binary_tree([1, 2, 3])
    q1 = create_binary_tree([1, 2, 3])
    result1 = solution.isSameTree(p1, q1)
    print(f"Test 1: p = [1,2,3], q = [1,2,3]")
    print(f"Result: {result1}")  # Expected: True

    # Test case 2
    p2 = create_binary_tree([1, 2])
    q2 = create_binary_tree([1, None, 2])
    result2 = solution.isSameTree(p2, q2)
    print(f"\nTest 2: p = [1,2], q = [1,null,2]")
    print(f"Result: {result2}")  # Expected: False

    # Test case 3
    p3 = create_binary_tree([1, 2, 1])
    q3 = create_binary_tree([1, 1, 2])
    result3 = solution.isSameTree(p3, q3)
    print(f"\nTest 3: p = [1,2,1], q = [1,1,2]")
    print(f"Result: {result3}")  # Expected: False
