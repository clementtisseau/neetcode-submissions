class Solution:
    def maxArea(self, heights: List[int]) -> int:
        lo, hi = 0, len(heights)-1

        max_water = 0
        while lo<hi:
            width = hi - lo
            height = min(heights[lo], heights[hi])
            max_water = max(max_water, height*width)
            
            if heights[lo] < heights[hi]:
                lo += 1
            else:
                hi -= 1

        return max_water
