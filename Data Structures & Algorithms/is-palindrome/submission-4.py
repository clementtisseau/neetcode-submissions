class Solution:
    def isPalindrome(self, s: str) -> bool:
        t = "".join(c for c in s if c.isalnum()).lower()
        l = len(t)

        for i in range(l//2):
            if t[i] != t[l-1-i]:
                return False
        return True