class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False

        f1 = [0]*26
        for c in s1:
            f1[ord(c)-ord('a')] += 1

        fw = [0]*26
        for c in s2[:n1]:
            fw[ord(c)-ord('a')] += 1

        for out, inc in zip(s2, s2[n1:]):
            if fw == f1:
                return True
            fw[ord(out)-ord('a')] -= 1
            fw[ord(inc)-ord('a')] += 1
        
        return fw == f1
            