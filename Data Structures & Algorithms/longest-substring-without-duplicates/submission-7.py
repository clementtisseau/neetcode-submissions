class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        n = len(s)

        max_s = 1 if n>0 else 0

        for j in range(1, n):
            subs = s[i:j+1]

            while s[j] in s[i:j]:
                i += 1
                subs = s[i:j+1]
            max_s = max(max_s, len(subs))


        return max_s