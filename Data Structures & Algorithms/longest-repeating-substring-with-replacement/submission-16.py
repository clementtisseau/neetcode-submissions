class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        # for a given window : len(window) - freq_most_common_char <= k
        max_len = 0
        freq = [0]*26

        i = 0
        for j in range(len(s)):
            freq[ord(s[j])-ord('A')] += 1
            l_w = j+1-i
            idx_most_freq_c = max([k for k in range(26)], key= lambda k:freq[k])

            if l_w - freq[idx_most_freq_c] <= k:
                max_len = max(max_len, l_w)
            else:
                freq[ord(s[i])-ord('A')] -= 1
                i += 1
        
        return max_len
