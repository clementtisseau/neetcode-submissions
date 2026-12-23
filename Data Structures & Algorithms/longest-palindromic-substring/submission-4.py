class Solution:
    def longestPalindrome(self, s: str) -> str:
        

        def build_pal(i,j):
            if j == i+1 and s[i]!=s[j]:
                return ""
            if (i>0 and j<len(s)-1) and s[i-1] == s[j+1]:
                return build_pal(i-1, j+1)
            return s[i:j+1]
        
        ans = [build_pal(k,k) for k in range(len(s))] + [build_pal(k,k+1) for k in range(len(s)-1)]

        res = ""
        for ss in ans:
            if len(ss) > len(res):
                res = ss
        
        return res