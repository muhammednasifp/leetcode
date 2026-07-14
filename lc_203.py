# LeetCode 203. Remove Linked List Elements
#
# Problem:
# Given the head of a linked list and an integer `val`, remove all the nodes
# of the linked list that have Node.val == val, and return the new head.
#
# Example:
# Input:  head = [1,2,6,3,4,5,6], val = 6
# Output: [1,2,3,4,5]
#
# Approach:
# 1. Create a dummy node that points to the head. This helps handle the case
#    where the head itself needs to be removed.
# 2. Use a pointer `current` that always stays on the node BEFORE the node
#    being checked.
# 3. If `current.next.val == val`, skip that node by updating:
#       current.next = current.next.next
# 4. Otherwise, move `current` forward.
# 5. Return `dummy.next` as the new head.
#
# Time Complexity: O(n)
# Space Complexity: O(1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head

        current = dummy

        while current.next:
            if current.next.val == val:
                current.next = current.next.next
            else:
                current = current.next

        return dummy.next