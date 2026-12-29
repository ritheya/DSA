# high frequency sorting
class Solution:
    def frequencySort(self, s: str) -> str:
        dct={}
        for stri in s:
            if stri in dct:
                dct[stri]+=1
            else:
                dct[stri]=1
        sort_dct=sorted(dct.items(),key=lambda x:x[1],reverse=True)
        result=''
        for char,count in sort_dct:
              result+=char*count
        return result
s=Solution()
print(s.frequencySort("cccaaa"))