class Solution:
    def validPalindrome(self, s: str) -> bool:

        def palindrome(s):
            i,j = 0,len(s)-1
            while i<j:
                if s[i]==s[j]:
                    i+=1
                    j-=1
                else:
                    return False
            return True


        i, j = 0, len(s)-1
        while i<j:
            if s[i]==s[j]:
                i+=1
                j-=1
            else:
                return palindrome(s[i:j]) or palindrome(s[i+1:j+1])
        
        return True