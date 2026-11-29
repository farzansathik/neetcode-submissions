class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        s_set = set()
        a = 0
        b = 0
        res = 0

        while b <= len(s) - 1:
            if s[b] not in s_set:
                s_set.add(s[b])
                res = max(res, len(s_set))
                b += 1
            else:
                s_set.remove(s[a])
                a += 1

        return res


