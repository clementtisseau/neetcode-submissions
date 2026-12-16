class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        n = len(strs[0])
        for s in strs:
            n = min(n, len(s))

        for i in range(n):
            if any(strs[0][i] != strs[k][i] for k in range(len(strs))):
                return strs[0][:i]
        
        return strs[0][:n]