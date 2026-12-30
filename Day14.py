
# Two sum using pointer but better way is hashmap when it is unsorted
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        arr=[]
        for i,n in enumerate(nums):
            arr.append((n,i))
        arr.sort()
        l=0
        r=len(nums)-1
        while l<r:
            if arr[l][0]+arr[r][0]==target:
                return [arr[l][1],arr[r][1]]
            elif arr[l][0]+arr[r][0]>target:
                r-=1
            else:
                l+=1
s=Solution()
print(s.twoSum(nums=[2,7,5,1],target=9))
print(s.twoSum(nums=[1, 2, 4, 6],target=6))

# Two sum II because it is sorted
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l=0
        r=len(numbers)-1
        while l<r:
            if numbers[l]+numbers[r]==target:
                return [l+1,r+1]
            elif numbers[l]+numbers[r]>target:
                r-=1
            else:
                l+=1
s=Solution()
print(s.twoSum(numbers=[1,2,7,11],target=9))

# 3 sum
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        i=0
        l=1
        r=len(nums)-1
        lst=[]
        for i in range(len(nums)):
         if i>0 and nums[i]==nums[i-1]:
            continue
         l=i+1
         r=len(nums)-1
         while l<r:
            if nums[i]+nums[l]+nums[r]==0:
                lst.append([nums[i],nums[l],nums[r]])
                l+=1
                r-=1
                while l<r and nums[l]==nums[l-1]:
                 l+=1
                while l<r and nums[r]==nums[r+1]:
                   r-=1
            elif nums[i]+nums[l]+nums[r]>0:
                r-=1
            else:
                l+=1
        return lst
so=Solution()
print(so.threeSum([-1,0,1,2,-1,-4]))

# 4 sum
class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        lst=[]
        i=0
        j=0
        l=0
        r=len(nums)-1
        for i in range(len(nums)):
            if i>0 and nums[i]==nums[i-1]:
                continue
            for j in range(i+1,len(nums)):
                if j>i+1 and nums[j]==nums[j-1]:
                    continue
                l=j+1
                r=len(nums)-1
                while l<r:
                    n=nums[i]+nums[j]+nums[l]+nums[r]
                    if n==target:
                        lst.append([nums[i],nums[j],nums[l],nums[r]])
                        l+=1
                        r-=1
                        while l<r and nums[l]==nums[l-1]:
                            l+=1
                        while l<r and nums[r]==nums[r+1]:
                            r-=1
                    elif n>target:
                        r-=1
                    else:
                        l+=1
        return lst       


