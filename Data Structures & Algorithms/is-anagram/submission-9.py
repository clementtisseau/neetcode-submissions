class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d_s = {}
        for c in s:
            d_s[c] = d_s.get(c, 0) + 1
        d_t = {}
        for c in t:
            d_t[c] = d_t.get(c, 0) + 1 

        return d_s == d_t