from functools import cache
class Solution:
    def numDecodings(self, s: str) -> int:
        
        @cache
        def count(i):                # nombre de façons de décoder s[0..i]
            if i < 0:
                return 1             # chaîne vide

            res = 0
            if s[i] != "0":                           # dernier morceau : 1 chiffre
                res += count(i-1)
            if i > 0 and "10" <= s[i-1:i+1] <= "26":  # dernier morceau : 2 chiffres
                res += count(i-2)
            return res
        
        return count(len(s)-1)
            