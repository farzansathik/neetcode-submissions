class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = ""
        min_range = min(len(word1), len(word2))
        
        for i in range(min_range):
            res += word1[i]
            res += word2[i]
        remaining = abs(len(word2) - len(word1))    
        if remaining != 0:
            if len(word1) == min_range:
                for e in word2[min_range:]:
                    res += e
            else:
                for e in word1[min_range:]:
                    res += e

        return res

