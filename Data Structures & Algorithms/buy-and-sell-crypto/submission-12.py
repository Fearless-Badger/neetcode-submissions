class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        min_val = prices[0]
        for price in prices:
            
            profit = price - min_val
            max_profit = max(max_profit, profit)
            
            if price < min_val:
                min_val=price

        return max_profit

            