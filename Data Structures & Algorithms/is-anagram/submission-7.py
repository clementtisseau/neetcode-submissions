class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d_freq = {}
        if len(s) != len(t):
            return False
        for c, d in zip(s,t):
            d_freq[c] = d_freq.get(c, 0) + 1
            d_freq[d] = d_freq.get(d, 0) - 1
        return all(v == 0 for v in d_freq.values())
