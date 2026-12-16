class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = len(heights)
        i, j = 0, l-1
        m_area = 0
        while i<j:
            x1 = heights[i]
            x2 = heights[j]
            c_area = (j-i)*min(x1, x2)
            m_area = max(m_area, c_area)

            if x1 < x2:
                i += 1
            else:
                j -= 1
        return m_area
