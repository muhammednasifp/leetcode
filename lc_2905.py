# LeetCode 2095. Delete the Middle Node of a Linked List
#
# Problem:
# You are given the head of a singly linked list.
# Delete the middle node and return the head of the modified linked list.
#
# The middle node is the ⌊n / 2⌋th node using 0-based indexing.
#
# Example:
# Input:  head = [1,3,4,7,1,2,6]
# Output: [1,3,4,1,2,6]
#
# Approach:
# 1. Create a dummy node pointing to the head. This allows us to easily
#    remove the head if necessary.
# 2. Use two pointers:
#      - slow moves one step at a time.
#      - fast moves two steps at a time.
# 3. When fast reaches the end of the list, slow will be positioned just
#    before the middle node.
# 4. Remove the middle node by updating:
#        slow.next = slow.next.next
# 5. Return dummy.next as the new head.
#
# Time Complexity: O(n)
# Space Complexity: O(1)

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head

        slow = dummy
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        slow.next = slow.next.next

        return dummy.next