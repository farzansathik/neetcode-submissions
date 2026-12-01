class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        majority = len(nums) // 3
        map = defaultdict(int)
        res = []
        for i in nums:
            map[i] += 1
        
        for el, count in map.items():
            if count > majority:
                res.append(el)
        return res

        