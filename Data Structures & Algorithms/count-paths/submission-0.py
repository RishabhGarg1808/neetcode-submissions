class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        memo = [[0] * n for _ in range(m)]
        
        def rec(i,j):
            if i == m-1 and j== n-1:
                memo[i][j] = 1
                return 1
            
            if i >= m or j >= n:
                return 0 
            if memo[i][j]:
                return memo[i][j]

            memo[i][j] = rec(i+1,j) + rec(i,j+1)
            return memo[i][j]
        
        return rec(0,0)