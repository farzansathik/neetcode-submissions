class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        a = 0
        b = 1

        while b < len(prices):
            if prices[a] < prices[b]:
                temp_profit = prices[b] - prices[a]
                profit = max(profit, temp_profit)
            else:
                a = b
            b += 1    
        return profit
            