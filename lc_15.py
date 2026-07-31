# LeetCode 15. 3Sum
#
# Problem:
# Given an integer array nums, return all unique triplets
# [nums[i], nums[j], nums[k]] such that:
#
#     nums[i] + nums[j] + nums[k] == 0
#
# The solution set must not contain duplicate triplets.
#
# Example:
# Input:  nums = [-1,0,1,2,-1,-4]
# Output: [[-1,-1,2],[-1,0,1]]
#
# Approach (Sorting + Two Pointers):
# 1. Sort the array.
# 2. Iterate through each element and treat it as the first number
#    of the triplet.
# 3. Skip duplicate values for the first number to avoid duplicate
#    triplets.
# 4. Use two pointers:
#       - left starts just after i.
#       - right starts at the end of the array.
# 5. Calculate the sum of the three numbers.
#       - If sum == 0, store the triplet.
#       - Skip duplicate values for both pointers.
#       - Move both pointers inward.
#       - If sum > 0, move right leftward to decrease the sum.
#       - If sum < 0, move left rightward to increase the sum.
# 6. Continue until all possible triplets are checked.
#
# Time Complexity: O(n²)
# Space Complexity: O(1)
# (Ignoring the space used by the output list.)

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        # Sort the array so that two-pointer technique can be applied.
        nums.sort()

        result = []
        n = len(nums)

        # Choose each element as the first element of the triplet.
        for i in range(n - 2):

            # Skip duplicate first elements to avoid duplicate triplets.
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = n - 1

            # Search for two numbers whose sum equals -nums[i].
            while left < right:

                total = nums[i] + nums[left] + nums[right]

                # Triplet found.
                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])

                    # Skip duplicate values on the left.
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1

                    # Skip duplicate values on the right.
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1

                    # Move both pointers to search for the next triplet.
                    left += 1
                    right -= 1

                # Sum is too large, decrease it.
                elif total > 0:
                    right -= 1

                # Sum is too small, increase it.
                else:
                    left += 1

        return result