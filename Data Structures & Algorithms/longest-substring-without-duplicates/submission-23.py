class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a = 0
        res = 0
        charset = set()

        for b in range(len(s)):
            while s[b] in charset:
                charset.remove(s[a])
                a += 1
            charset.add(s[b])
            res = max(res, b - a + 1)
        return res