class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        idx_to_store = []
        res = [0] * len(temperatures)

        for i, t in enumerate(temperatures):
            
            while len(idx_to_store)>0 and t > temperatures[idx_to_store[-1]]:   # while there is a lower temperature
                j = idx_to_store.pop()
                res[j] = i-j
            idx_to_store.append(i)
            
        return res
