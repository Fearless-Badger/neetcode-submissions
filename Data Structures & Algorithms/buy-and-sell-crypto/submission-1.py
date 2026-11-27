class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_prof = 0

        min_val, r = prices[0], 1

        while r < len(prices):
            cur_val = prices[r]

            if cur_val > min_val:
                max_prof = max(max_prof, ( cur_val - min_val ))
            else:
                min_val = cur_val

            r += 1

        return max_prof
