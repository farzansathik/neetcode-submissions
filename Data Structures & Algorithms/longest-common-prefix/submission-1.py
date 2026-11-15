class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        min_length = 999
        for i in strs:
            if len(i) < min_length:
                min_length = len(i)
        res = ""
        for i in range(min_length):
            for e in strs:
                if e[i] != strs[0][i]:
                    return res
            res += strs[0][i]
        return res

            