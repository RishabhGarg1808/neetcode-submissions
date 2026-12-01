class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n,m = len(text1), len(text2)
        memo = [[-1] * m for _ in range(n)]

        def rec(i,j):
            if i >= n or j >= m:
                return 0

            if text1[i] == text2[j]:
                return 1 + rec(i+1,j+1)
            if memo[i][j] != -1:
                return memo[i][j]

            memo[i][j] =  max(rec(i+1,j),rec(i,j+1))
            return memo[i][j]
        
        return rec(0,0)
        