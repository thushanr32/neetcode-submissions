class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0

        L = 0
        R = 1
        max_price = 0
        curr_price = 0

        while L <= R and R < len(prices):
            left_price = prices[L]
            right_price = prices[R]

            if right_price - left_price < 0:
                curr_price = 0
                L += 1
            else:
                curr_price = right_price - left_price
                max_price = max(curr_price, max_price)
                R += 1

        return max_price

            
        

        