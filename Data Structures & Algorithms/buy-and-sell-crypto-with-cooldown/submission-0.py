class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        memo = {}
        def rec(i, flag):
            if i >= n:
                return 0
            if (i,flag) in memo:
                return memo[(i,flag)]
                
            cooldown = rec(i+1,flag)
            
            if flag:
                buy = rec(i+1,not flag) - prices[i]
                memo[(i,flag)] = max(buy,cooldown)
                return memo[(i,flag)]
            else:
                sell = rec(i+2, not flag) + prices[i]
                memo[(i,flag)] = max(sell,cooldown)
                return memo[(i,flag)]

        
        return rec(0,True)