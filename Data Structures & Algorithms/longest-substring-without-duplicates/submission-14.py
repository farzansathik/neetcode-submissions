class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = set()
        a = 0
        c = 0
        for b in range(len(s)):
            while s[b] in res:
                res.remove(s[a])
                a += 1
            res.add(s[b])
            c = max(c, b - a + 1)
        return c
