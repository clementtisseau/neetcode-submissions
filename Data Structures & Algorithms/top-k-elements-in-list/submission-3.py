class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1
        
        truple = [(freq[n], i, n) for i, n in enumerate(freq.keys())]
        truple.sort(reverse=True)
        keys = [n for _, _, n in truple]

        return keys[:k]

