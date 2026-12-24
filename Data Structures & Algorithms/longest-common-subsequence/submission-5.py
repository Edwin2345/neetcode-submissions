class Solution:
    # two idcies for each stirng, if match lcs grows by one,
    # if not, that amx of shifitng only 1 strign (to compare logenst possible)
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        cache = [[-1] * len(text2) for _ in range(len(text1))]

        def lcs(i1, i2):
            # base case: reached end of either string
            if i1 >= len(text1) or i2 >= len(text2):
                return 0
            # chracters match, compare next pair
            if text1[i1] == text2[i2]:
                return 1 + lcs(i1 + 1, i2 + 1)
            if cache[i1][i2] != -1:
               return cache[i1][i2]

            # otherwise, return max of comaprign and shifitng onyl 1 strign
            cache[i1][i2] = max(lcs(i1 + 1, i2), lcs(i1, i2 + 1))
            return cache[i1][i2]

        return lcs(0, 0)
