class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1>n2:
            return False

        freq_s1 = [0]*26
        for c in s1:
            freq_s1[ord(c)-ord('a')] += 1

        freq_win = [0]*26
        for j in range(n1):
            freq_win[ord(s2[j])-ord('a')] += 1

        for j in range(n1, n2):
            if freq_s1 == freq_win:
                return True
            freq_win[ord(s2[j-n1])-ord('a')] -= 1
            freq_win[ord(s2[j])-ord('a')] += 1

        return freq_s1 == freq_win
