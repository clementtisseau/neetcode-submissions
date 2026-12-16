class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i, j = 0, 1
        n = len(s)

        max_s = 0 if n != 1 else 1

        while j < n:
            subs = s[i:j+1]

            if s[j] not in s[i:j]:
                max_s = max(max_s, len(subs))
                j += 1
            else:
                i += 1

        return max_s