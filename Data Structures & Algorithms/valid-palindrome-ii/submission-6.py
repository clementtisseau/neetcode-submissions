class Solution:
    def validPalindrome(self, s: str) -> bool:
        
        def vpal(ss):
            i, j = 0, len(ss)-1

            while i<j:
                if ss[i] != ss[j]:
                    return False
                i += 1
                j -= 1
            
            return True
        

        i, j = 0, len(s)-1
        while i<j:
            if s[i] != s[j]:
                return vpal(s[i:j]) or vpal(s[i+1:j+1])
                
            i += 1
            j -= 1
        
        return True