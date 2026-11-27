class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        profit = 0
        
        l, r = 0, 1

        while r < len(prices):
            cur_profit = prices[r] - prices[l]
            
            while cur_profit > profit and r < len(prices) - 1:
                profit = cur_profit
                r += 1
                cur_profit = prices[r] - prices[l]

            if prices[l] >= prices[r]:
                l = r

            profit = max(profit, cur_profit)
            
            r += 1

        return profit
