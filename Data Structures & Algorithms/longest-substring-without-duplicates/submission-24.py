class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        max_l = 0
        
        win = set()
        i = 0
        for j in range(len(s)):

            # i = j-len(win)      # the index of the fist item of the window
            while s[j] in win and i<j:
                win.remove(s[i])
                i += 1

            # Here, win is empty i = j, or win doesn't have duplicate anymore
            # So we add the item
            win.add(s[j])
            max_l = max(max_l, len(win))
            
        return max_l