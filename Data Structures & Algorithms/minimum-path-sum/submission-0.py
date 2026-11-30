class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        
        n ,m = len(grid), len(grid[0])

        memo = [[-1] *m for _ in range(n)]

        def rec(i,j):
            if i>=n or j >=m:
                return 1e32

            if i == n-1 and j == m-1:
                return grid[i][j]
            
            if memo[i][j] != -1:
                return memo[i][j]
            
            memo[i][j] = grid[i][j] + min(rec(i+1,j), rec(i,j+1))
            return memo[i][j]
        
        return rec(0,0)