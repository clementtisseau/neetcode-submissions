class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d_freq = {}
        max_freq = 0
        for n in nums:
            d_freq[n] = d_freq.get(n, 0) + 1
            max_freq = max(max_freq, d_freq[n])
        
        buckets = [[] for _ in range(max_freq)]
        for n, f in d_freq.items():
            buckets[f-1].append(n)

        res = [n for buck in buckets for n in buck]
        return res[-k:]