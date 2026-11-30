class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        min_iter = len(min(strs))
        res = ""
        for i in range(min_iter):
            for e in strs:
                if e[i] != strs[0][i]:
                    return res
            res += strs[0][i]
        return res