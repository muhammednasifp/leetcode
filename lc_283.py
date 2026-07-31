# LeetCode 283. Move Zeroes
#
# Problem:
# Given an integer array nums, move all the 0's to the end of the array
# while maintaining the relative order of the non-zero elements.
#
# Example:
# Input:  nums = [0,1,0,3,12]
# Output: [1,3,12,0,0]
#
# Approach (Two-Pointer Technique):
# 1. Initialize two pointers:
#       - slow: Points to the position where the next non-zero element
#               should be placed.
#       - fast: Traverses the entire array from left to right.
# 2. Iterate through the array using the fast pointer.
# 3. Whenever a non-zero element is found:
#       - Swap nums[slow] and nums[fast].
#       - Increment slow to point to the next available position.
# 4. Continue until fast reaches the end of the array.
# 5. Since every non-zero element is moved to the front in order,
#    all the zeros automatically end up at the end.
#
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def moveZeroes(self, nums: List[int]) -> None:

        # slow points to the position where the next non-zero
        # element should be placed.
        slow = 0

        # fast scans every element in the array.
        for fast in range(len(nums)):

            # Process only non-zero elements.
            if nums[fast] != 0:

                # Swap the current non-zero element with the
                # element at the slow pointer.
                nums[slow], nums[fast] = nums[fast], nums[slow]

                # Move slow to the next position.
                slow += 1