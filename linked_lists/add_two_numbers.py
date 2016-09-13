"""
Add Two Numbers

Problem: You are given two non-empty linked lists representing two non-negative integers.
The digits are stored in reverse order, and each of their nodes contains a single digit.
Add the two numbers and return the sum as a linked list.
You may assume the two numbers do not contain any leading zero, except the number 0 itself.

Example:
Input: l1 = [2,4,3], l2 = [5,6,4]
Output: [7,0,8]
Explanation: 342 + 465 = 807.

Time Complexity: O(max(n, m)) - traverse both lists
Space Complexity: O(max(n, m)) - result linked list
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: ListNode
        :type l2: ListNode
        :rtype: ListNode
        """
        dummy = ListNode()
        current = dummy
        carry = 0

        while l1 or l2 or carry:
            # Get values from current nodes
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            # Calculate sum and carry
            total = val1 + val2 + carry
            carry = total // 10
            digit = total % 10

            # Create new node
            current.next = ListNode(digit)
            current = current.next

            # Move to next nodes
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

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
    l1 = create_linked_list([2, 4, 3])
    l2 = create_linked_list([5, 6, 4])
    result1 = solution.addTwoNumbers(l1, l2)
    print(f"Test 1: l1 = [2,4,3], l2 = [5,6,4]")
    print(f"Result: {print_linked_list(result1)}")  # Expected: [7,0,8]

    # Test case 2
    l3 = create_linked_list([0])
    l4 = create_linked_list([0])
    result2 = solution.addTwoNumbers(l3, l4)
    print(f"\nTest 2: l1 = [0], l2 = [0]")
    print(f"Result: {print_linked_list(result2)}")  # Expected: [0]

    # Test case 3
    l5 = create_linked_list([9, 9, 9, 9, 9, 9, 9])
    l6 = create_linked_list([9, 9, 9, 9])
    result3 = solution.addTwoNumbers(l5, l6)
    print(f"\nTest 3: l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]")
    print(f"Result: {print_linked_list(result3)}")  # Expected: [8,9,9,9,0,0,0,1]
