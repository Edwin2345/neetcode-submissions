class Solution:
    # subsequence, can delte soem or none fo the letters, put there positiosn must be the same
    # idea: use 2 indices and compre L,R --> if current character matche, increment both indices lenght of longest = 1 + LCS(i1+1, i2+1)
    # if current character doesnt match, take amx of icnrmeneitng oen as we could match current charctr with later oen
    # Bottom up: make a 2d grid with the chars of text1 and text ns rows and columns respectively
    #need N+1 rows and M+1 colums as final state with LCS is when index are past end of stirng (N,M)
    # TC: O(N*M) as we iterate throguh all 2d grids
    # SC: O(N*M) for grid
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        N, M = len(text1), len(text2)
        dp = []
        for _ in range(N+1):
            dp.append([0] *(M+1))
        
        for i in range(N):
            for j in range(M):
                #update next index's state
                #matching charcter
                if text1[i] == text2[j]:
                   dp[i+1][j+1] = 1 + dp[i][j]
                #not a match, take the max of only incuementing one of the pointers
                else:
                   dp[i+1][j+1] = max(dp[i+1][j], dp[i][j+1])         

        return dp[N][M]
