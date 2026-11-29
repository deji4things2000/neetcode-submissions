class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        res = 0

        for price, previous in zip(prices[1:], prices):
            if price > previous:
                diff = price - previous
                res+=diff
        return res
