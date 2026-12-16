class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n = len(strs)
        l_min = min(len(s) for s in strs)
        for i in range (l_min):
            c = strs[0][i]
            if all(s[i] == c for s in strs):
                continue
            else:
                return strs[0][:i]
                
        return strs[0][:l_min]