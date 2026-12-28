class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        freq={}
        freq1={}
        for char in s:
            freq[char]=freq.get(char,0)+1
        for char in t:
            freq1[char]=freq1.get(char,0)+1
        if freq==freq1:
            return True
        return False
        