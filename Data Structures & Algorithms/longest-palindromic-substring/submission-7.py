class Solution:
    def longestPalindrome(self, s: str) -> str:
        start, end = 0, 0   # indices of the best longestPalindrome

        for k in range(len(s)):
            for i,j in [(k,k), (k,k+1)]:
                while i>=0 and j<len(s) and s[i]==s[j]:
                    i -= 1
                    j += 1
                # at this point, either i=-1, j=len(s), or s[i]!=s[j]
                # so the palindrome is s[i+1:j]
                # s[i+1:j] has length:      (j-1) - (i+1) + 1 = j-i-1
                # s[start:end] has length:  (end-1) - start + 1 = end - start
                if j-i-1 > end-start:
                    start, end = i+1, j
        
        return s[start:end]