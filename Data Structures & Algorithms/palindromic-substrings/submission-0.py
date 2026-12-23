class Solution:
    def countSubstrings(self, s: str) -> int:
        
        count = 0

        for k in range(len(s)):
            for i,j in [(k,k), (k,k+1)]:
                while i>=0 and j<len(s) and s[i]==s[j]:
                    i -= 1
                    j += 1
                    count += 1
                # i = -1 or j = len(s) or s[i]!=s[j]
        
        return count