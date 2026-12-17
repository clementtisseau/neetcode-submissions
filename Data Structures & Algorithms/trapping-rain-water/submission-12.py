class Solution:
    def trap(self, height: List[int]) -> int:
        lo, hi = 0, len(height)-1

        max_left, max_right = 0, 0

        water = 0

        while lo<hi:    # <= ?

            if height[lo]<height[hi]:
                max_left = max(max_left, height[lo])

                water += max(max_left - height[lo+1], 0)
                lo += 1

            else:
                max_right = max(max_right, height[hi])

                water += max(max_right - height[hi-1], 0)
                hi -= 1
        
        return water