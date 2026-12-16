class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Each word can be characterized by its frequency tuple
        d_ana = {}

        for s in strs:
            freq = [0]*26
            for c in s:
                freq[ord(c)-ord('a')] += 1
            f_tuple = tuple(freq)
            d_ana.setdefault(f_tuple, []).append(s)
        
        return [v for v in d_ana.values()]
