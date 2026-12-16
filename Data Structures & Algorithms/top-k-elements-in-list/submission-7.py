class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d_freq = {}
        max_freq = 0
        for n in nums:
            d_freq[n] = d_freq.get(n, 0) + 1
            max_freq = max(max_freq, d_freq[n])
        
        l = [[] for _ in range(max_freq)]
        for n in d_freq.keys():
            l[d_freq[n]-1].append(n)
        
        return [n for f in l for n in f][-k:]