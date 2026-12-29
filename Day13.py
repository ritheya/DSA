# 344. Reverse String
# Write a function that reverses a string. The input string is given as an array of characters s.
# You must do this by modifying the input array in-place with O(1) extra memory.
# Example 1:
# Input: s = ["h","e","l","l","o"]
# Output: ["o","l","l","e","h"]

class Solution:
    def reverseString(self,s:list[str]) ->list[str]:
        l=0
        r=len(s)-1
        while l<r:
            s[l],s[r]=s[r],s[l]
            l+=1
            r-=1    
so=Solution()
print(so.reverseString(s=["h","e","l","l","o"]))

# 345. Reverse Vowels of a String
# Given a string s, reverse only all the vowels in the string and return it.
# The vowels are 'a', 'e', 'i', 'o', and 'u', and they can appear in both lower and upper cases, more than once.
# Example 1:
# Input: s = "IceCreAm"
# Output: "AceCreIm"
class Solution:
    def reverseVowels(self, s: str) -> str:
        l=0
        r=len(s)-1
        vow=('a','e','i','o','u','A','E','I','O','U')
        s=list(s)
        while l<r:
            if s[l] not in vow: 
                l+=1
            elif s[r] not in vow:
                r-=1
            else:
                s[l],s[r]=s[r],s[l]
                l+=1
                r-=1
        return ''.join(s)
s=Solution()
print(s.reverseVowels("IceCreAm"))

# 541. Reverse String II
# Given a string s and an integer k, reverse the first k characters for every 2k characters counting from the start of the string.
# If there are fewer than k characters left, reverse all of them. If there are less than 2k but greater than or equal to k characters, then reverse the first k characters and leave the other as original.
# Example 1:
# Input: s = "abcdefg", k = 2
# Output: "bacdfeg"
# Example 2:
# Input: s = "abcd", k = 2
# Output: "bacd"
class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        s=list(s)
        start=0
        while start<len(s):
            l=start
            r=min(start+k-1,len(s)-1)
            while l<r:
              s[l],s[r]=s[r],s[l]
              l+=1
              r-=1
            start+=2*k
        return ''.join(s)
