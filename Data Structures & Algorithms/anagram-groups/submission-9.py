class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        t_freq = {}
        
        for s in strs:
            
            l_freq = [0]*26
            for c in s:
                l_freq[ord(c)-ord('a')] += 1
            
            t_freq.setdefault(tuple(l_freq), []).append(s)

        return list(t_freq.values())