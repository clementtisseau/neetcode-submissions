class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        max_s = 0
        i = 0
        for j, c in enumerate(s):
            while c in seen:
                seen.remove(s[i])
                i += 1
            seen.add(c)
            max_s = max(max_s, j - i + 1)
        return max_s