class Solution:
    # two idcies for each stirng, if match lcs grows by one: 1 + lcs(i1 + 1, i2 + 1),
    # if not, that amx of shifitng only 1 strign max(lcs(i1 + 1, i2), 1 + lcs(i1, i2 + 1))
    #TC: O(N*M), SC; O(N*M)
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        #make a dp grid 
        L1, L2 = len(text1), len(text2)
        dp = [[0]*(L2+1) for _ in range(L1+1)]

        #base case, when either string reaches end, LCS is 0
        for i1 in range(L1):
            dp[i1][L2] = 0
        for i2 in range(L2):
            dp[L1][i2] = 0

        #work backward from ends to get LCS of both string
        for i1 in range(L1-1,-1,-1):
            for i2 in range(L2-1,-1,-1):
                #matching character
                if text1[i1] == text2[i2]:
                   dp[i1][i2] = 1 + dp[i1 +1][i2 + 1]
                #non matchign thke the best of both shifts
                else:
                   dp[i1][i2] = max(dp[i1 + 1][i2], dp[i1][i2+1])  

        return  dp[0][0]
