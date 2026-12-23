from math import inf
from typing import List


class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        n = len(prices)
        if k == 0 or n < 2:
            return 0

        # Unlimited-transaction regime (reduces to LeetCode 122)
        if k >= n // 2:
            return sum(
                prices[i] - prices[i - 1]
                for i in range(1, n)
                if prices[i] > prices[i - 1]
            )

        # buy[t]: best balance holding the t-th stock
        # sell[t]: best profit after completing at most t transactions
        buy = [-inf] * (k + 1)
        sell = [0] * (k + 1)

        for price in prices:
            for t in range(1, k + 1):
                if sell[t - 1] - price > buy[t]:
                    buy[t] = sell[t - 1] - price
                if buy[t] + price > sell[t]:
                    sell[t] = buy[t] + price

        return sell[k]