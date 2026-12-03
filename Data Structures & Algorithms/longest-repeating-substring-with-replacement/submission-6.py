class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        map = defaultdict(int)
        res = 0
        
        a = 0

        for b in range(len(s)):
            map[s[b]] += 1

            if (b - a + 1) - max(map.values()) > k:
                map[s[a]] -= 1
                a += 1 

            res = max(res, b - a + 1)
        return res
