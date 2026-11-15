class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max = 0
        for i in range(len(prices)):
            for e in range(i+1,len(prices)):
                if (prices[e] - prices[i]) > max:
                    max = prices[e] - prices[i]
        return max             