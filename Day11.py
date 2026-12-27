# ransomenote
class Solution:
    def canConstruct(self,ransomeNote: str,magazine: str) ->bool:
        dct={}
        for stri in magazine:
            if stri in dct:
                dct[stri]+=1
            else:
               dct[stri]=1
        for stri in ransomeNote:
            if stri not in dct or dct[stri] == 0:
                return False
            dct[stri] -= 1
        return True
s=Solution()
print(s.canConstruct('aa','aab'))

# top k elements
class Solution:
    def topKFrequent(self,nums:list[int],k:int)->list[int]:
         dct={}
         for n in nums:
            if n in dct:
                dct[n]+=1
            else:
                dct[n]=1
         sorted_dct=sorted(dct.items(),key=lambda x:x[1],reverse=True)
         result=[]
         for key,value in sorted_dct[:k]:
             result.append(key)
         return result
s=Solution()
print(s.topKFrequent([1,1,1,2,2,3],2))
 