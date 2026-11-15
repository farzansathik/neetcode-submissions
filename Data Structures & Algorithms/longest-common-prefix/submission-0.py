class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        min = 999
        for i in strs:
            x = len(i)
            if x < min:
                min = x               
        res = ""
        for i in range(min):
            for e in strs:
                if e[i] != strs[0][i]:
                    return res
            res += strs[0][i]
        return res

            