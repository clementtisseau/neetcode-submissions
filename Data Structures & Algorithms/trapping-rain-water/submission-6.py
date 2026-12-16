class Solution:
    
    def trap(self, height: List[int]) -> int:
        
        # ___________
        # time complexity : O(n²) -> we want O(n)
        
        
        max_v = 0

        def addVol(j,i):
            ans = 0
            max_height = min(height[j], height[i])
            for k in range(j+1,i):  # by design we know that 
                ans += (max_height-height[k])
            return ans

        j = 0
        while j<len(height)-1:
            i = j+1
            idx_max_h = i
            while i<len(height):
                if height[i] >= height[j]:  # if higher wall, ...
                    idx_max_h = i 
                    break   # ... we break the loop
                else: 
                    if height[i] > height[idx_max_h]:
                        idx_max_h = i
                    i += 1
            
            max_v += addVol(j,idx_max_h)
            j = idx_max_h
        
        return max_v