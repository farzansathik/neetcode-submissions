class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = defaultdict(int)
        for i in nums:
            map[i] += 1
        sorted_map = sorted(map.items(), key=lambda item: item[1], reverse=True)
        res = []
        for i in sorted_map:
            res.append(i[0])
        return res[:k]
                