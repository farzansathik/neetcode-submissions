class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(len(prices) - 1):
            for e in range(i,len(prices), 1):
                temp_profit = prices[e] - prices[i]
                if profit < temp_profit:
                    profit = temp_profit
        return profit