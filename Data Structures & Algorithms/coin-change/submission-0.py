class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
         
        seen = defaultdict(int) 
        def rec(amount):
            
            if amount <= 0:
                return 0
            
            if seen[amount]:
                return seen[amount]

            res = 1e9
            for c in coins:
                if amount -c >=0:
                    res = min(res, 1+ rec(amount-c))
            
            seen[amount] = res
            return res
        
        res = rec(amount)

        return -1 if res >= 1e9 else res


            