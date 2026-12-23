class Solution:
    #start poitn is (0,0), end poitn is (m-1, n-1), can onyl move right (+1 row), or down(+1 column)
    #brute force, make a recusive fucntion that trys both options (can onyl move in 1 direction at a time)
    #TC: O(M*N) as each state (grid square) is comptued at most once
    #SC: O(M*N) for the dp grid
    def uniquePaths(self, m: int, n: int) -> int:
        #make M*N grid initally filly with zeo, except m-1 and n-1 squar e= 1
        dp = [[0]*n for _ in range(m)]
        dp[m-1][n-1] = 1

        #fill in the grid bakcwarss, workign towards the start
        for i in range(m-1,-1,-1):
            for j in range(n-1,-1,-1):
                #add number of solutions from going 1 down if applciable
                dp[i][j] += dp[i+1][j] if i + 1 < m else 0

                #add number of solutiosn goign 1 right if applciable
                dp[i][j] += dp[i][j+1] if j+1 < n else 0
       
        return dp[0][0]

         