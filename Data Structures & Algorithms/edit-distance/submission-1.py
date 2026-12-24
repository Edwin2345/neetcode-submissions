class Solution:
    # three actions, insert, delete, replace on word1 only, return min numebr of operatiosn (distance) of a word
    # both ar elowercase only
    # Brute force: two poitners iterating through each word, if chars match, return 0 + editWord(i)
    # if not, try the three actions and return 1 + editWord()
    # TC: O(3^(W1+W2) as for eahc of the w1 +  w2 character there is at most 3 options
    # SC: O(W1 + W2) for call stack
    def minDistance(self, word1: str, word2: str) -> int:
        cache = [[-1] * len(word2) for _ in range(len(word1))]

        def editWord(i1, i2):
            # end of word1, number of ops = remaining lenght of word2
            # all inserts
            if i1 >= len(word1):
                return len(word2) - i2
            # end of word 2, num of ops = remaining legnht of word1
            # all deletes
            if i2 >= len(word2):
                return len(word1) - i1
            #already computed value in cache
            if cache[i1][i2] != -1:
                return cache[i1][i2]

            # characters match, go to next indices
            if word1[i1] == word2[i2]:
                cache[i1][i2] = 0 + editWord(i1 + 1, i2 + 1)
            else:
                # otherwise return the min number of ops based on the 3 possible acitons
                deleteNumOps = 1 + editWord(i1 + 1, i2)  # you delete cur by jumping to next character
                insertNumOps = 1 + editWord(i1, i2 + 1)  # you insert the correct character before curr
                replaceNumOps = 1 + editWord(i1 + 1, i2 + 1)  # replace cur with correct, and advanced next on both
                cache[i1][i2] =  min(deleteNumOps, insertNumOps, replaceNumOps)
            
            return cache[i1][i2]

        return editWord(0, 0)
