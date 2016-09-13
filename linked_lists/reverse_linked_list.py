"""
Reverse Linked List

Problem: Given the head of a singly linked list, reverse the list, and return the reversed list.

Example:
Input: head = [1,2,3,4,5]
Output: [5,4,3,2,1]

Time Complexity: O(n) - single pass through list
Space Complexity: O(1) - constant space
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head):
        """
        :type head: ListNode
        :rtype: ListNode
        """
        prev = None
        current = head

        while current:
            next_temp = current.next  # Store next node
            current.next = prev       # Reverse the link
            prev = current           # Move prev forward
            current = next_temp      # Move current forward

        return prev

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
    result1 = solution.reverseList(head1)
    print(f"Test 1: Original = [1,2,3,4,5]")
    print(f"Result: {print_linked_list(result1)}")  # Expected: [5,4,3,2,1]

    # Test case 2
    head2 = create_linked_list([1, 2])
    result2 = solution.reverseList(head2)
    print(f"\nTest 2: Original = [1,2]")
    print(f"Result: {print_linked_list(result2)}")  # Expected: [2,1]

    # Test case 3
    head3 = create_linked_list([])
    result3 = solution.reverseList(head3)
    print(f"\nTest 3: Original = []")
    print(f"Result: {print_linked_list(result3)}")  # Expected: []
