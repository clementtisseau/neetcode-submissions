class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d_ang = {}

        for s in strs:
            s_count = [0]*26
            for c in s:
                s_count[ord(c) - ord('a')] += 1
            d_ang.setdefault(tuple(s_count), []).append(s)

        return list(d_ang.values())
