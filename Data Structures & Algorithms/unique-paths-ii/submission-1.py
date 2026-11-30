class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        n,m = len(obstacleGrid), len(obstacleGrid[0])
        memo = [[0] * m for _ in range(n)]

        def rec(i,j):

            if i >= n or j >= m or obstacleGrid[i][j]:
                return 0
            
            if i == n-1 and j == m-1:
                return 1
            if memo[i][j]:
                return memo[i][j]
            memo[i][j] = rec(i+1,j) + rec(i,j+1)
            return memo[i][j]
        
        return rec(0,0)
