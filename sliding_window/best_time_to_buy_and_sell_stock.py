class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        sorted_prices = sorted(prices, reverse=True)
        if sorted_prices == prices:
            return 0 # no profit can be made

prices = [10,1,5,6,7,1]
prices = [10,8,7,5,2]
print(Solution().maxProfit(prices))
