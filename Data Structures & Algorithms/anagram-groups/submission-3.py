class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d_ang = {}

        for i, s in enumerate(strs):
            strs[i] = "".join(sorted(s))
            d_ang.setdefault(strs[i], []).append(s)
        
        return list(d_ang.values())