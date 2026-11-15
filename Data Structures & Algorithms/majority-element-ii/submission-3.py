class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums) 
        a = n / 3  
        res = []
        map = defaultdict(int)
        for i in nums:
            map[i] += 1
        for e, o in map.items():
            if o > a:
                res.append(e)
        return res