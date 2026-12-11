# Ransom Note
# Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.
# Each letter in magazine can only be used once in ransomNote
# Example 1:
# Input: ransomNote = "a", magazine = "b"
# Output: false
# Example 2:
# Input: ransomNote = "aa", magazine = "ab"
# Output: false
# Example 3:
# Input: ransomNote = "aa", magazine = "aab"
# Output: true
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        dct={}
        for char in magazine:
            if char in dct:
                dct[char]+=1
            else:
                dct[char]=1
        for char in ransomNote:
            if char not in dct:
                return False
            elif dct[char]==0:
                return False
            else:
                dct[char]-=1
        return True

