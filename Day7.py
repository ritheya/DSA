# Most Frequent Even Element
# iven an integer array nums, return the most frequent even element.
# If there is a tie, return the smallest one. If there is no such element, return -1.
# Example 1:
# Input: nums = [0,1,2,2,4,4,1]
# Output: 2
# Explanation:
# The even elements are 0, 2, and 4. Of these, 2 and 4 appear the most.
# We return the smallest one, which is 2.
# Example 2:
# Input: nums = [4,4,4,9,2,4]
# Output: 4
# Explanation: 4 is the even element appears the most.
# Example 3:
# Input: nums = [29,47,21,41,13,37,25,7]
# Output: -1
# Explanation: There is no even element.

class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        dct={}
        for num in nums:
            if num%2==0 :
                if num in dct:
                 dct[num]+=1
                else:
                 dct[num]=1
        if not dct:
           return -1
        maxi=max(dct.values())
        result=[]
        for key,value in dct.items():
           if value==maxi:
              result.append(key)
        return min(result)

    
# . Majority Element
# Given an array nums of size n, return the majority element.
# The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.
# Example 1:
# Input: nums = [3,2,3]
# Output: 3
# Example 2:
# Input: nums = [2,2,1,1,1,2,2]
# Output: 2
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        dct={}
        for num in nums:
            if num in dct:
                dct[num]+=1
            else:
                dct[num]=1
        maxi=max(dct.values())
        for key,values in dct.items():
            if values==maxi:
             return key
# or
        nums.sort()
        return nums[len(nums)//2]
s=Solution()
print(s.majorityElement([3,2,3]))
print(s.majorityElement([2,2,1,1,1,2,2]))