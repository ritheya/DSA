# Valid Anagram
# Given two strings s and t, return true if t is an anagram of s, and false otherwise.
# Example 1:
# Input: s = "anagram", t = "nagaram"
# Output: true
# Example 2:
# Input: s = "rat", t = "car"
# Output: false

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if sorted(s)==sorted(t):
            return True
        return False
# Remove Duplicates from Sorted Array
# You are given an integer array nums sorted in non-decreasing order. Let k be the number of distinct elements in nums.
# Modify nums in-place so that its first k elements contain each distinct value exactly once, in sorted order.
# Return k.
# Only the first k elements of nums are checked. The remaining elements can have any value, and you do not need to change the length of the array.
# The judge will test your solution with the following code:
# If all assertions pass, then your solution will be accepted.
# Example 1:
# Input: nums = [1,1,2]
# Output: 2, nums = [1,2,_]
# Explanation: Your function should return k = 2, with the first two elements of nums being 1 and 2 respectively.
# It does not matter what you leave beyond the returned k (hence they are underscores).
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if len(nums)==0:
            return 0
        l=1
        for r in range(1,len(nums)):
            if nums[r]!=nums[r-1]:
                nums[l]=nums[r]
                l+=1
        return l
#Valid Palindrome
# A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.
# Given a string s, return true if it is a palindrome, or false otherwise.
# Example 1:
# Input: s = "A man, a plan, a canal: Panama"
# Output: true
# Explanation: "amanaplanacanalpanama" is a palindrome.
class Solution:
    def isPalindrome(self, s: str) -> bool:
        result=''
        for i in s:
            if i.isalnum():
                result+=i.lower()
        l=0
        r=len(result)-1
        while l<r:
             if result[l]!=result[r]:
                  return False
             l+=1
             r-=1  
        return True        

