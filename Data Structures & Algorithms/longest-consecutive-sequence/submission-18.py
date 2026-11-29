class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sorted_nums = sorted(set(nums))
        map = defaultdict(list)
        if len(sorted_nums) == 0:
            return 0
        first = sorted_nums[0]
        map[first].append(first)

        for i in range(1,len(sorted_nums)):
            curr = sorted_nums[i]
            prev = sorted_nums[i - 1]
            if curr == prev + 1:
                map[first].append(curr)
            else:
                first = curr
                map[first].append(first)
        return max(len(run) for run in map.values())

