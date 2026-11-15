class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        map = defaultdict(int)
        for i in nums:
            map[i] += 1
        x = map.items()
        max_value = -1
        max_key = -1
        for key, value in x:
            if value > max_value:
                max_value = value
                max_key = key
        # print(max_value)
        return max_key
    