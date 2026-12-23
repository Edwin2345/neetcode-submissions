class Solution:
    # subsequence, can delte soem or none fo the letters, put there positiosn must be the same
    # idea: use 2 indices and compre L,R --> if current character matche, increment both indices lenght of longest = 1 + LCS(i1+1, i2+1)
    # if current character doesnt match, take amx of icnrmeneitng oen as we could match current charctr with later oen
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        N, M = len(text1), len(text2)
        cache = []
        for _ in range(N):
            cache.append([-1] * M)

        def lcs(i1, i2):
            # reached end of a string, LCS is 0
            if i1 >= N or i2 >= M:
                return 0
            # already computed lcs
            if cache[i1][i2] != -1:
                return cache[i1][i2]

            # if current char's match, lenght of longest is 1 + LCS of next indicies
            if text1[i1] == text2[i2]:
                cache[i1][i2] = 1 + lcs(i1 + 1, i2 + 1)
            # otherwise, if they dotn match its the max of incrmenting only 1,
            # to see if current char ever match
            else:
                cache[i1][i2] = max(lcs(i1 + 1, i2), lcs(i1, i2 + 1))

            return cache[i1][i2]

        return lcs(0, 0)
