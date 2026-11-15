class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        a = 0
        b = len(s) - 1

        while a < b:
            temp = s[a]
            temp2 = s[b]
            s[a] = temp2
            s[b] = temp
            a += 1
            b -= 1
        