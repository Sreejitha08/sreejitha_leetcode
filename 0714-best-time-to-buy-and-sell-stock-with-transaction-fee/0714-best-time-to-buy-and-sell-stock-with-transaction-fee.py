class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        buy = -prices[0]
        sell = 0

        for i in range(1, len(prices)):
            prev_buy = buy
            prev_sell = sell

            buy = max(prev_buy, prev_sell - prices[i])
            sell = max(prev_sell, prev_buy + prices[i] - fee)

        return sell
