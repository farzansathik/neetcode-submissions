class Solution:
    def validWordSquare(self, words: List[str]) -> bool:
        c = 0
        for i in range(len(words)):
            temp = ""
            for e in words:
                if i < len(e):
                    temp += e[i]
            if words[i] == temp:
                c += 1 
        if c == len(words):
            return True
        else:
            return False