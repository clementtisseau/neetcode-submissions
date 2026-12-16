class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ans = ""
        is_prefix = True
        i = 0
        n = len(strs)
        l_min = min(len(s) for s in strs)
        while is_prefix and i<l_min:
            c = strs[0][i]
            if all(strs[s][i] == c for s in range(1,n)):
                i += 1
                ans += c
            else:
                is_prefix = False
                break
                
        return ans