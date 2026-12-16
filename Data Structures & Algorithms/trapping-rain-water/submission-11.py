class Solution:
    def trap(self, height: List[int]) -> int:
        lo, hi = 0, len(height)-1

        water = 0
        l_max, r_max = 0, 0
        while lo<hi: # maybe lo<=hi, we'll see
            
            l_max = max(l_max, height[lo])
            r_max = max(r_max, height[hi])

            if height[lo]<height[hi]:
                # we know that height[lo+1] is equal to height[lo]
                water += max(l_max-height[lo+1], 0)
                lo += 1
            else:
                water += max(r_max-height[hi-1], 0)
                hi -= 1

        return water