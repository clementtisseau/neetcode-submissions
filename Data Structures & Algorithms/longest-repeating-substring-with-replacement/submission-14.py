class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        freq = [0] * 26
        maxf = 0      # plus grande fréquence vue dans une fenêtre
        i = 0
        max_len = 0

        for j in range(len(s)):
            c = ord(s[j]) - ord('A')
            freq[c] += 1
            maxf = max(maxf, freq[c])        # seul s[j] peut faire monter le max

            if (j - i + 1) - maxf > k:       # fenêtre [i, j] invalide
                freq[ord(s[i]) - ord('A')] -= 1
                i += 1                       # on glisse d'un cran : la taille ne change pas

            max_len = max(max_len, j - i + 1)

        return max_len


            

