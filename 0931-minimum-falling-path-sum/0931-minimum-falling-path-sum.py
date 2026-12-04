class Solution(object):
    def minFallingPathSum(self, matrix):
        n=len(matrix)
        m=len(matrix[0])
        dp=[[0]*m for i in range(n)]
        for i in range(m):
            dp[0][i]=matrix[0][i]
        for i in range(1,n):
            for j in range(m):
                if j==0:
                    dp[i][j]=matrix[i][j]+min(dp[i-1][j],dp[i-1][j+1])
                elif j==m-1:
                    dp[i][j]=matrix[i][j]+min(dp[i-1][j-1],dp[i-1][j])
                else:
                    dp[i][j]=matrix[i][j]+min(dp[i-1][j-1],dp[i-1][j],dp[i-1][j+1])
        return min(dp[-1])