# LeetCode 125. Valid Palindrome
#
# Problem:
# Given a string s, determine whether it is a palindrome,
# considering only alphanumeric characters and ignoring cases.
#
# A palindrome reads the same forward and backward after
# removing non-alphanumeric characters.
#
# Example:
# Input:  s = "A man, a plan, a canal: Panama"
# Output: True
#
# Input:  s = "race a car"
# Output: False
#
# Approach (Two-Pointer Technique):
# 1. Initialize two pointers:
#       - left at the beginning of the string.
#       - right at the end of the string.
# 2. Move the left pointer forward until it points to an
#    alphanumeric character.
# 3. Move the right pointer backward until it points to an
#    alphanumeric character.
# 4. Compare the lowercase versions of the characters.
#       - If they are different, the string is not a palindrome.
#       - Return False.
# 5. If they match, move both pointers inward.
# 6. Continue until the pointers meet or cross.
# 7. If all comparisons match, return True.
#
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def isPalindrome(self, s: str) -> bool:

        # An empty string is considered a palindrome.
        if not s:
            return True

        # Initialize two pointers.
        left = 0
        right = len(s) - 1

        # Continue until the pointers meet.
        while left < right:

            # Skip non-alphanumeric characters from the left.
            while left < right and not s[left].isalnum():
                left += 1

            # Skip non-alphanumeric characters from the right.
            while left < right and not s[right].isalnum():
                right -= 1

            # Compare characters ignoring case.
            if s[left].lower() != s[right].lower():
                return False

            # Move both pointers toward the center.
            left += 1
            right -= 1

        # All characters matched.
        return True