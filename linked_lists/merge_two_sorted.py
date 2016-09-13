"""
Merge Two Sorted Lists

Problem: You are given the heads of two sorted linked lists list1 and list2.
Merge the two lists in a one sorted list. The list should be made by splicing together the nodes of the first two lists.
Return the head of the merged linked list.

Example:
Input: list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]

Time Complexity: O(n + m) - traverse both lists
Space Complexity: O(1) - constant space
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        # Create a dummy node to simplify the code
        dummy = ListNode()
        current = dummy

        # Traverse both lists
        while list1 and list2:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next
            current = current.next

        # Append remaining nodes
        if list1:
            current.next = list1
        if list2:
            current.next = list2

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
    list1 = create_linked_list([1, 2, 4])
    list2 = create_linked_list([1, 3, 4])
    result1 = solution.mergeTwoLists(list1, list2)
    print(f"Test 1: list1 = [1,2,4], list2 = [1,3,4]")
    print(f"Result: {print_linked_list(result1)}")  # Expected: [1,1,2,3,4,4]

    # Test case 2
    list3 = create_linked_list([])
    list4 = create_linked_list([])
    result2 = solution.mergeTwoLists(list3, list4)
    print(f"\nTest 2: list1 = [], list2 = []")
    print(f"Result: {print_linked_list(result2)}")  # Expected: []

    # Test case 3
    list5 = create_linked_list([])
    list6 = create_linked_list([0])
    result3 = solution.mergeTwoLists(list5, list6)
    print(f"\nTest 3: list1 = [], list2 = [0]")
    print(f"Result: {print_linked_list(result3)}")  # Expected: [0]
