class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        max_prof = 0
        l, r = 0, 1
        while r < len(prices):
            if prices[r] < prices[l]:
                l = r
            else:
                max_prof = max(max_prof, prices[r] - prices[l])
            r += 1

        return max_prof
                
