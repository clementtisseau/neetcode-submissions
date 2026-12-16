class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        dict_ana = {}
        for c in range(len(s)):
            dict_ana[s[c]] = dict_ana.get(s[c], 0) + 1
            dict_ana[t[c]] = dict_ana.get(t[c], 0) - 1
        
        set_ana = set(dict_ana.values())

        return set_ana == {0}
