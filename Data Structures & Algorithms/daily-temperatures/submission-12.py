class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        result = [0]*len(temperatures)
        idx = []

        for i,t in enumerate(temperatures):
            
            while len(idx)>0 and temperatures[idx[-1]]<temperatures[i]:
                j = idx.pop()    
                result[j] = i-j
            idx.append(i)

        return result

