class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = dict()

        for s in strs:
            key = [0]*26
            for c in s:
                i = ord(c) - ord('a')
                key[i] += 1
            key = tuple(key)
            d.setdefault(key, []).append(s)

        return list(d.values())