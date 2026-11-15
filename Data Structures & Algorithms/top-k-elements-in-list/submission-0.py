class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = defaultdict(int)
        for i in nums:
            map[i] += 1
        items = map.items() 
        sorted_items = sorted(items, key=lambda item: item[1], reverse=True) 
        sorted_dict = dict(sorted_items)
        res = list(sorted_dict.keys())[:k]
        return res