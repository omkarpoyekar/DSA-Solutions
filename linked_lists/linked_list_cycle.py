"""
Linked List Cycle

Problem: Given head, the head of a linked list, determine if the linked list has a cycle in it.
There is a cycle in a linked list if there is some node in the list that can be reached again by continuously following the next pointer.
Internally, pos is used to denote the index of the node that tail's next pointer is connected to. Note that pos is not passed as a parameter.
Return true if there is a cycle in the linked list. Otherwise, return false.

Example:
Input: head = [3,2,0,-4], pos = 1
Output: true
Explanation: There is a cycle in the linked list, where the tail connects to the 1st node (0-indexed).

Time Complexity: O(n) - Floyd's cycle detection algorithm
Space Complexity: O(1) - constant space
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head):
        """
        :type head: ListNode
        :rtype: bool
        """
        if not head or not head.next:
            return False

        # Floyd's cycle detection algorithm (slow and fast pointers)
        slow = head
        fast = head.next

        while slow != fast:
            if not fast or not fast.next:
                return False
            slow = slow.next
            fast = fast.next.next

        return True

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

def create_cycle(head, pos):
    """Helper function to create a cycle at position pos"""
    if pos == -1 or not head:
        return head

    current = head
    cycle_node = None
    index = 0

    while current.next:
        if index == pos:
            cycle_node = current
        current = current.next
        index += 1

    current.next = cycle_node
    return head

if __name__ == "__main__":
    solution = Solution()

    # Test case 1: List with cycle
    head1 = create_linked_list([3, 2, 0, -4])
    head1_with_cycle = create_cycle(head1, 1)
    result1 = solution.hasCycle(head1_with_cycle)
    print(f"Test 1: List with cycle at position 1")
    print(f"Result: {result1}")  # Expected: True

    # Test case 2: List without cycle
    head2 = create_linked_list([1, 2])
    result2 = solution.hasCycle(head2)
    print(f"\nTest 2: List without cycle")
    print(f"Result: {result2}")  # Expected: False

    # Test case 3: Single node without cycle
    head3 = create_linked_list([1])
    result3 = solution.hasCycle(head3)
    print(f"\nTest 3: Single node")
    print(f"Result: {result3}")  # Expected: False
