class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        
        l_s_min = min(len(s) for s in strs)

        i = 0
        while i < l_s_min:
            c = strs[0][i]
            if all(s[i] == c for s in strs):
                i += 1
            else:
                break
        return strs[0][:i]
