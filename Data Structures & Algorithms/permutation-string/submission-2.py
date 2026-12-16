class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False

        f1 = [0]*26
        for c in s1:
            f1[ord(c)-ord('a')] += 1

        fw = [0]*26
        for i in range(n1-1):
            fw[ord(s2[i])-ord('a')] += 1

        for j in range(n1-1, n2):
            fw[ord(s2[j])-ord('a')] += 1
            if fw == f1:
                return True
            i = j-(n1-1)
            fw[ord(s2[i])-ord('a')] -= 1
        
        return False
            
        