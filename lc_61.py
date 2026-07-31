# LeetCode 61. Rotate List
#
# Problem:
# Given the head of a linked list, rotate the list to the right by k places
# and return the new head.
#
# Example:
# Input:  head = [1,2,3,4,5], k = 2
# Output: [4,5,1,2,3]
#
# Approach (Two-Pointer Technique):
# 1. Traverse the list once to calculate its length.
# 2. If the list is empty, return the head.
# 3. Reduce k using:
#        k = k % length
#    since rotating by the list length results in the same list.
# 4. If k == 0, or the list has only one node, return the original head.
# 5. Initialize two pointers, `slow` and `fast`, at the head.
# 6. Move `fast` forward by k nodes to create a gap of k nodes
#    between `slow` and `fast`.
# 7. Move both pointers together until `fast` reaches the last node.
#    At this point:
#       - `slow` is just before the new head.
#       - `fast` is the last node of the list.
# 8. Connect the last node to the original head:
#        fast.next = head
# 9. Update the new head:
#        head = slow.next
# 10. Break the link after `slow` to complete the rotation:
#        slow.next = None
# 11. Return the new head.
#
# Time Complexity: O(n)
# Space Complexity: O(1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        ptr = head
        length = 0

        # Calculate the length of the linked list.
        while ptr is not None:
            ptr = ptr.next
            length += 1

        # Handle the empty list case.
        if length == 0:
            return head

        # Reduce unnecessary rotations.
        k = k % length

        # No rotation needed.
        if head is None or head.next is None or k == 0:
            return head

        slow = head
        fast = head

        # Create a gap of k nodes between slow and fast.
        for _ in range(k):
            fast = fast.next

        # Move both pointers until fast reaches the last node.
        while fast.next is not None:
            slow = slow.next
            fast = fast.next

        # Connect the last node to the original head.
        fast.next = head

        # Update the new head.
        head = slow.next

        # Break the list to complete the rotation.
        slow.next = None

        return head