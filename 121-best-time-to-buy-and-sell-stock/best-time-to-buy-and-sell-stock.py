class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_p = prices[0]
        max_p = 0

        for i in range(1, len(prices)):
            if prices[i] < min_p:
                min_p = prices[i]

            profit = prices[i] - min_p

            if profit > max_p:
                max_p = profit

        return max_p