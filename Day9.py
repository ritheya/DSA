# Longest Substring Without Repeating Characters
# Given a string s, find the length of the longest substring without duplicate characters.
# Exampl1
# Explanation: The answer is "b", with the length of 1.e 1:
# Input: s = "abcabcbb"
# Output: 3
# Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.
# Example 2:
# Input: s = "bbbbb"
# Output: 1
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen=set()
        left=0
        max_length=0
        for right in range(len(s)):
              while s[right] in seen:
                seen.remove(s[left])
                left+=1
              seen.add(s[right])
              length=right-left+1
              max_length=max(max_length,length)
        return max_length
#  Longest Nice Subarray
# class Solution:
    def longestNiceSubarray(self, nums: list[int]) -> int:
        mask=0
        left=0
        max_length=0
        for right in range(len(nums)):
            while mask & nums[right]:
                mask ^= nums[left]
                left+=1
            mask |=nums[right]
            length=right-left+1
            max_length=max(max_length,length)
        return max_length

        