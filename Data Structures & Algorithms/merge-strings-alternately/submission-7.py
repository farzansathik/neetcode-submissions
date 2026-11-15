class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = []
        l = len(word1)
        if len(word2) < len(word1):
            l = len(word2)

        a = 0
        while a != l:
            res.append(word1[a])
            res.append(word2[a])
            a += 1
        res.append(word1[a:])
        res.append(word2[a:])
        res = "".join(res)
        return res
