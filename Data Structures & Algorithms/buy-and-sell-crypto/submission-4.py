class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy,sell = 0,len(prices)-1
        max_profit = 0
        min_buy = prices[buy]
        for price in prices:
            min_buy = min(min_buy,price)
            if min_buy>=price: continue
            max_profit = max(max_profit,price-min_buy)
        return max_profit