class Solution:
    def trap(self, height: List[int]) -> int:
        max_v = 0

        def addVol(j,i):
            ans = 0
            max_height = min(height[j], height[i])
            if i-j == 0:    # if j and i are too close
                return 0
            else:
                for k in range(j+1,i):  # by design we know that 
                    ans += (max_height-height[k])
            return ans

        j = 0
        while j<len(height)-1:
            i = j+1
            idx_max_h = i
            while i<len(height):
                if height[i] >= height[j]: 
                    idx_max_h = i 
                    # problème ici, il faut que i soit 2 cases devant j au moins, sinon ça vaut 0
                    break   # on a trouvé un mur plus grand, on sort de la boucle
                else: 
                    if height[i] > height[idx_max_h]:
                        idx_max_h = i
                    i += 1
            
            max_v += addVol(j,idx_max_h)
            j = idx_max_h
        
        return max_v

                    
