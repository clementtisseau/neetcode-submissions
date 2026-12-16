class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d_freq = {}
        max_freq = 0
        for n in nums:
            d_freq[n] = d_freq.get(n, 0) + 1
            max_freq = max(max_freq, d_freq[n])
        
        ans = [[] for _ in range(max_freq)]
        for n in d_freq:
            ans[d_freq[n]-1].append(n)

        res = [n for freq in ans for n in freq]
        return res[::-1][:k]