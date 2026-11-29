class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        res = 0
        while r <= len(prices) - 1:
            if prices[l] > prices[r]:
                l = r
                r += 1
            else:
                temp = prices[r] - prices[l]
                res = max(res, temp)
                r += 1
        return res

        