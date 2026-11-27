class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_prof = 0

        left, right = 0, 1

        while right < len(prices):
            if prices[left] < prices[right]:
                max_prof = max(max_prof, ( prices[right] - prices[left] ) )
            else:
                left = right
            right += 1

        return max_prof