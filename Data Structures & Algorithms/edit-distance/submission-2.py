class Solution:
    # three actions, insert, delete, replace on word1 only, return min numebr of operatiosn (distance) of a word
    # both ar elowercase only
    # TC: O(W1*W2) as we comptue each state at most once (a satte is compinaiton of indices)
    # SC: O(W1*w2) for dp grid
    def minDistance(self, word1: str, word2: str) -> int:
        #make a dp grid where eahc value is min numberof opratiosn from the index combination (i1, i2)
        L1, L2 = len(word1), len(word2)
        dp = [[0]*(L2 + 1) for _ in range(L1 + 1)]

        #base case: end of word2, # of ops lenght of remain word1 (delete only)
        for i1 in range(L1 + 1):
            dp[i1][L2] = L1 - i1
        #base case: end of word1, # of ops lenght of remiang word2 (insert only)
        for i2 in range(L2 + 1):
            dp[L1][i2] = L2 - i2
        
        #work backwords to find min number of ops in entire stirng, starting from ends of each word
        for i1 in range(L1-1, -1, -1):
            for i2 in range(L2-1, -1, -1):
                #characters match, state vlaue is just # ops form next index
                if word1[i1] == word2[i2]:
                   dp[i1][i2] = 0 + dp[i1 + 1][i2 + 1]
                #characters dont match, take the min of the 3 possible ops
                else:
                   deleteNumOps = 1 + dp[i1 + 1][i2] # delete so we skip 
                   insertNumOps = 1 + dp[i1][i2 + 1] #insert before current i1 
                   replaceNumOps = 1 + dp[i1 + 1][i2 + 1] #replace to make current char equal, compare next in both words
                   dp[i1][i2] = min(deleteNumOps, insertNumOps, replaceNumOps)

        return dp[0][0]
