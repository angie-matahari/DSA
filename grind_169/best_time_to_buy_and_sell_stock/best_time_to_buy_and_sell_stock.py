from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        for i, b in enumerate(prices):
            # no need to iterate over index smaller than i
            for j, s in enumerate(prices):
                if i < j:
                    profit = prices[j] - prices[i]
                    max_profit = profit if profit > max_profit else max_profit
        return max_profit


class Solution2:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = [0]
        for i, b in enumerate(prices):
            print(f"Buying at {b} on day {i}")
            if prices[i] < len(prices):
                print("Prices after buying:")
                print(f"Selling at {prices[i+1:]} on day {i+1}")
                profits = [s-b for s in prices[i+1:]]
                print(f"Profits: {profits}")
                max_profit.extend(profits)
        print(f"Max profit list: {max_profit}")
        return max(max_profit)


class Solution3:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float("inf")
        max_profit = 0
        for i, b in enumerate(prices):
            if prices[i] < min_price:
                min_price = prices[i]
            elif prices[i] - min_price > max_profit:
                max_profit = prices[i] - min_price
        return max_profit


if __name__ == "__main__":
    prices = [1,4,1,4,3,1]
    # [7,1,5,3,6,4]
    # [7,6,4,3,1]
    # [4,7,1,2]
    # [1, 2]
    solution2 = Solution2()
    print(f"Max profit (Solution2): {solution2.maxProfit(prices)}")
