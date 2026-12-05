class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # for i in range(len(prices)):
        #     for j in range(i+1,len(prices)):
        #         if prices[i]>prices[j]:
        #             continue
        #         else:
        #             profit=max(profit,prices[j]-prices[i])
        # return profit
        buy = prices[0]
        profit = 0
        for i in range(1,len(prices)):
            sell = prices[i]
            profit=max(profit,sell-buy)
            buy = min(sell,buy)
        return profit