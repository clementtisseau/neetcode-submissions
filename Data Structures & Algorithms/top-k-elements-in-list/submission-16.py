class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        max_freq = 0
        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1
            max_freq = max(max_freq, freq[n])

        buckets = [[] for _ in range(max_freq)]

        for n in freq:
            buckets[freq[n]-1].append(n)
        
        ans = [n for buck in buckets for n in buck]

        return ans[-k:]
