# LeetCode 19. Remove Nth Node From End of List
#
# Problem:
# Given the head of a linked list, remove the nth node from the end of the list
# and return its head.
#
# Example:
# Input:  head = [1,2,3,4,5], n = 2
# Output: [1,2,3,5]
#
# Approach (Two-Pointer Technique):
# 1. Create a dummy node that points to the head. This simplifies handling
#    the case where the head itself needs to be removed.
# 2. Initialize two pointers, `slow` and `fast`, at the dummy node.
# 3. Move `fast` forward by (n + 1) steps to create a gap of n nodes
#    between `slow` and `fast`.
# 4. Move both pointers one step at a time until `fast` reaches the end.
# 5. At this point, `slow` will be just before the node that needs to
#    be removed.
# 6. Remove the target node by updating:
#        slow.next = slow.next.next
# 7. Return `dummy.next` as the new head.
#
# Time Complexity: O(n)
# Space Complexity: O(1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        dummy = ListNode(0)
        dummy.next = head

        slow = dummy
        fast = dummy

        # Create a gap of n nodes between slow and fast.
        for _ in range(n + 1):
            fast = fast.next

        # Move both pointers until fast reaches the end.
        while fast is not None:
            slow = slow.next
            fast = fast.next

        # Remove the nth node from the end.
        slow.next = slow.next.next

        return dummy.next 