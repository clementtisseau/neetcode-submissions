class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d_freq = {}
        max_freq = 0
        for n in nums:
            d_freq[n] = d_freq.get(n, 0) + 1
            max_freq = max(max_freq, d_freq[n])
        
        buckets = [[] for _ in range(max_freq+1)]
        for n in d_freq:
            buckets[d_freq[n]].append(n)
        
        ans = [n for buck in buckets for n in buck]

        return ans[::-1][:k]