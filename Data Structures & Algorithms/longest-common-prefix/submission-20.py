class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        max_len = max(len(s) for s in strs)

        for j in range(max_len):
            ss = strs[0][:j+1]
            if any(s[:j+1] != ss for s in strs):
                return strs[0][:j] if j > 0 else ""
        
        return strs[0][:max_len+1]