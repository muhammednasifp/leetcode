# LeetCode 3217. Delete Nodes From Linked List Present in Array
#
# Problem:
# You are given an integer array `nums` and the head of a linked list.
# Remove every node from the linked list whose value appears in `nums`,
# and return the head of the modified linked list.
#
# Example:
# Input:  nums = [1,2,3], head = [1,2,4,5]
# Output: [4,5]
#
# Approach:
# 1. Convert `nums` into a hash set for O(1) average-time lookups.
# 2. Create a dummy node pointing to the head to simplify deletion,
#    especially when the head itself needs to be removed.
# 3. Use a pointer `current` that always stays on the node BEFORE the
#    node being checked.
# 4. If `current.next.val` exists in the hash set, remove that node by:
#        current.next = current.next.next
#    Otherwise, move `current` forward.
# 5. Continue until the end of the linked list.
# 6. Return `dummy.next` as the new head.
#
# Time Complexity:
#   O(n + m)
#   n = number of nodes in the linked list
#   m = number of elements in nums
#
# Space Complexity:
#   O(m) for the hash set.

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:

        # Convert the array into a hash set for fast membership checking.
        hash_set = set(nums)

        # Dummy node helps handle deletion of the head node.
        dummy = ListNode(0)
        dummy.next = head

        # Start from the dummy node.
        current = dummy

        while current.next:

            # If the next node's value exists in nums, skip that node.
            if current.next.val in hash_set:
                current.next = current.next.next
            else:
                # Otherwise, move to the next node.
                current = current.next

        # Return the updated head of the linked list.
        return dummy.next