"""
Remove Nth Node From End of List

Problem: Given the head of a linked list, remove the nth node from the end of the list and return its head.

Example:
Input: head = [1,2,3,4,5], n = 2
Output: [1,2,3,5]

Time Complexity: O(n) - two passes through list
Space Complexity: O(1) - constant space
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head, n):
        """
        :type head: ListNode
        :type n: int
        :rtype: ListNode
        """
        # Create a dummy node to handle edge cases
        dummy = ListNode(0)
        dummy.next = head

        # First pass: count the total number of nodes
        length = 0
        current = head
        while current:
            length += 1
            current = current.next

        # Find the position from the beginning (0-indexed)
        target_index = length - n

        # Second pass: find and remove the target node
        current = dummy
        for i in range(target_index):
            current = current.next

        # Remove the target node
        current.next = current.next.next

        return dummy.next

def create_linked_list(values):
    """Helper function to create linked list from list of values"""
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head

def print_linked_list(head):
    """Helper function to print linked list"""
    values = []
    current = head
    while current:
        values.append(current.val)
        current = current.next
    return values

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    head1 = create_linked_list([1, 2, 3, 4, 5])
    result1 = solution.removeNthFromEnd(head1, 2)
    print(f"Test 1: Original = [1,2,3,4,5], n = 2")
    print(f"Result: {print_linked_list(result1)}")  # Expected: [1,2,3,5]

    # Test case 2
    head2 = create_linked_list([1])
    result2 = solution.removeNthFromEnd(head2, 1)
    print(f"\nTest 2: Original = [1], n = 1")
    print(f"Result: {print_linked_list(result2)}")  # Expected: []

    # Test case 3
    head3 = create_linked_list([1, 2])
    result3 = solution.removeNthFromEnd(head3, 1)
    print(f"\nTest 3: Original = [1,2], n = 1")
    print(f"Result: {print_linked_list(result3)}")  # Expected: [1]
