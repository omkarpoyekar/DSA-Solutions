"""
Subtree of Another Tree

Problem: Given the roots of two binary trees root and subRoot, return true if there is a subtree of root with the same structure and node values of subRoot and false otherwise.
A subtree of a binary tree tree is a tree that consists of a node in tree and all of this node's descendants. The tree tree could also be considered as a subtree of itself.

Example:
Input: root = [3,4,5,1,2], subRoot = [4,1,2]
Output: true

Time Complexity: O(n * m) - n nodes in root, m nodes in subRoot
Space Complexity: O(h) - recursion stack, h is tree height
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSubtree(self, root, subRoot):
        """
        :type root: TreeNode
        :type subRoot: TreeNode
        :rtype: bool
        """
        if not subRoot:
            return True
        if not root:
            return False

        # Check if trees are identical starting from current node
        if self.isSameTree(root, subRoot):
            return True

        # Check left and right subtrees
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def isSameTree(self, p, q):
        """Helper function to check if two trees are identical"""
        if not p and not q:
            return True
        if not p or not q:
            return False
        if p.val != q.val:
            return False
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
    root1 = create_binary_tree([3, 4, 5, 1, 2])
    subRoot1 = create_binary_tree([4, 1, 2])
    result1 = solution.isSubtree(root1, subRoot1)
    print(f"Test 1: root = [3,4,5,1,2], subRoot = [4,1,2]")
    print(f"Result: {result1}")  # Expected: True

    # Test case 2
    root2 = create_binary_tree([3, 4, 5, 1, 2, None, None, None, None, 0])
    subRoot2 = create_binary_tree([4, 1, 2])
    result2 = solution.isSubtree(root2, subRoot2)
    print(f"\nTest 2: root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2]")
    print(f"Result: {result2}")  # Expected: False

    # Test case 3
    root3 = create_binary_tree([1, 1])
    subRoot3 = create_binary_tree([1])
    result3 = solution.isSubtree(root3, subRoot3)
    print(f"\nTest 3: root = [1,1], subRoot = [1]")
    print(f"Result: {result3}")  # Expected: True
