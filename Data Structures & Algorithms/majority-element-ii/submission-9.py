class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        map = defaultdict(int)
        for i in nums:
            map[i] += 1
            
            if len(map) > 2:
                new_map = defaultdict(int)
                for a, e in map.items():
                    if e > 1:
                        new_map[a] = e - 1
                map = new_map    
                


        res = []
        for key in map:
            if nums.count(key) > len(nums) / 3:
                res.append(key)

        return res