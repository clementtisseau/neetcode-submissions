class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = []
        idx = []

        for i, t in enumerate(temperatures):
            result.append(0)
        
            while len(idx) > 0 and temperatures[idx[-1]] < t:
                j = idx.pop()
                result[j] = i-j

            idx.append(i)
        
        return result