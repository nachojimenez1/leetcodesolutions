class Solution(object):
    def minPathSum(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        n = len(grid)
        m = len(grid[0])

        dp = [[1] * m for _ in range(n)]

        for i in range(n):
            for j in range(m):
                if i == 0 and j == 0:
                    dp[i][j] = grid[i][j]
                elif i == 0:
                    dp[i][j] = grid[i][j] + dp[i][j-1]
                elif j == 0:
                    dp[i][j] = grid[i][j] + dp[i-1][j]
                else:
                    sum1 = grid[i][j] + dp[i][j-1]
                    sum2 = grid[i][j] + dp[i-1][j]

                    if(sum1 <= sum2): 
                        dp[i][j] = sum1
                    else:
                        dp[i][j] = sum2
        
        return dp[n-1][m-1]