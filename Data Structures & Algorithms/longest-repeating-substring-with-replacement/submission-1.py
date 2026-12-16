class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = [0] * 26
        max_freq = 0
        i = 0

        for j in range(len(s)):
            idx = ord(s[j]) - ord('A')
            freq[idx] += 1
            max_freq = max(max_freq, freq[idx])  # ne baisse jamais

            if (j - i + 1) - max_freq > k:       # fenêtre trop grande
                freq[ord(s[i]) - ord('A')] -= 1
                i += 1                           # glisse d'un cran

        return len(s) - i