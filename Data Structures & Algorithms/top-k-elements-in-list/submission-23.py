class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = defaultdict(int)
        res = []
        for i in nums:
            map[i] += 1
        sorted_map = sorted(map, key=map.get, reverse=True)
        # print(sorted_map)
        return sorted_map[:k]
        