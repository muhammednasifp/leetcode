# LeetCode 234. Palindrome Linked List
#
# Problem:
# Given the head of a singly linked list, determine whether it is a palindrome.
#
# A palindrome is a sequence that reads the same forward and backward.
#
# Example:
# Input:  head = [1,2,2,1]
# Output: True
#
# Input:  head = [1,2]
# Output: False
#
# Approach:
# 1. Use two pointers:
#      - slow moves one step at a time.
#      - fast moves two steps at a time.
# 2. As slow moves, store each value from the first half of the list
#    in a stack.
# 3. When the loop ends:
#      - If fast is not None, the list has an odd number of nodes,
#        so skip the middle node.
#      - If fast is None, the list has an even number of nodes,
#        so start comparing immediately.
# 4. Compare each node in the second half with the top of the stack.
#    Since a stack follows the Last-In-First-Out (LIFO) principle,
#    the values are retrieved in reverse order.
# 5. If any pair of values is different, return False.
# 6. If all values match, return True.
#
# Time Complexity: O(n)
# Space Complexity: O(n)
#
# Note:
# This solution uses extra space (a stack). An optimized solution
# exists that reverses the second half of the linked list and
# achieves O(1) extra space.

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:

        # Stack to store the values of the first half of the list.
        stack = []

        # Initialize both pointers at the head.
        slow = head
        fast = head

        # Traverse the list.
        # slow moves one node at a time.
        # fast moves two nodes at a time.
        while fast and fast.next:

            stack.append(slow.val)

            # Move slow one step.
            slow = slow.next

            # Move fast two steps.
            fast = fast.next.next

        # If fast is not None, the list contains an odd number of nodes.
        # Skip the middle node because it does not need to be compared.
        if fast:
            slow = slow.next

        # Compare the second half with the first half stored in the stack.
        while slow:

            # If the values do not match,
            # the list is not a palindrome.
            if slow.val != stack.pop():
                return False

            # Move to the next node.
            slow = slow.next

        # All values matched.
        return True