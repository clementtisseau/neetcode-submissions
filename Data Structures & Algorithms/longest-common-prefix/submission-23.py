class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        min_len = min(len(s) for s in strs)
        if not min_len:
            return "" 

        for j in range(min_len):
            ss = strs[0][:j+1]
            if any(s[:j+1] != ss for s in strs):
                return strs[0][:j] if j > 0 else ""
        
        return strs[0][:min_len]