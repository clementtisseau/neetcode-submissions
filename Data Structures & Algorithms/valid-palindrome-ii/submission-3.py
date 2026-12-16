class Solution:
    def validPalindrome(self, s: str) -> bool:
        n = len(s)

        l_is_ok = True
        l_del = 0
        i, j = 0, n-1
        while i<j:
            if s[i] == s[j]:
                i += 1
                j -= 1
            else:
                if s[i+1] == s[j]:
                    l_del += 1
                    i += 2
                    j -= 1
                else:
                    l_is_ok = False
                    break
        
        if l_del > 1:
            l_is_ok = False
        

        r_is_ok = True
        r_del = 0
        i, j = 0, n-1
        while i<j:
            if s[i] == s[j]:
                i += 1
                j -= 1
            else:
                if s[i] == s[j-1]:
                    r_del += 1
                    i += 1
                    j -= 2
                else:
                    r_is_ok = False
                    break
        
        if r_del > 1:
            r_is_ok = False

        return l_is_ok or r_is_ok