class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = defaultdict(int)
        freq = []
        for i in range(len(nums) + 1):
            freq.append([])
        for n in nums:
            map[n] += 1
        for n, c in map.items():
            freq[c].append(n)
                
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)     
                if len(res) == k:
                    return res   