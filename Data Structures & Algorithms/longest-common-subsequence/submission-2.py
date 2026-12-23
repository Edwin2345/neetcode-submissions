class Solution:
    # lenght of common subsequence --> sequence where ou can delete >= 0 elements withotumoving letters
    # both strings have at least 1 character --> but if one of them was empty, lognest would be 0

    # think about comparing each index, if characters equal, that adds 1 to sequence and shift both indixe to next
    # if not, then LCS is the max between moving the indices of either
    # TC: O(N*M) as we compute the LCS startign from each of the N*M combinations fo indices once
    # SC: O(N*M) for the cache + call stack
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        #cahce is a 2d array len(text1)*len(text2)
        cache = []
        for _ in range(len(text1)):
            cache.append([-1]*len(text2))

        def lcs(i1, i2):
            # reached end of either string -> LCS is 0
            if i1 >= len(text1) or i2 >= len(text2):
                return 0
            #computed LCS already
            if cache[i1][i2] != -1:
               return cache[i1][i2]

            # charcetrs match, at least 1 common character
            if text1[i1] == text2[i2]:
               cache[i1][i2] = 1 + lcs(i1 + 1, i2 + 1)
            # characters dont match, shift one string to see if one of current char will match later on
            else:
                cache[i1][i2] = max(lcs(i1 + 1, i2), lcs(i1, i2 + 1))
            return cache[i1][i2]

        return lcs(0, 0)
