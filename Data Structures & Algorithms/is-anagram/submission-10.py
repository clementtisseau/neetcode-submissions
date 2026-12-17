class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        freq = [0]*26
        for c,d in zip(s,t):
            freq[ord(c)-ord('a')]+=1
            freq[ord(d)-ord('a')]-=1

        return all(f==0 for f in freq)