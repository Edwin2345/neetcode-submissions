class Solution:
    # three actions, insert, delete, replace on word1 only, return min numebr of operatiosn (distance) of a word
    # both ar elowercase only
    # Brute force: two poitners iterating through each word, if chars match, return 0 + editWord(i)
    # if not, try the three actions and return 1 + editWord()
    # TC: O(3^(W1+W2) as for eahc of the w1 +  w2 character there is at most 3 options
    # SC: O(W1 + W2) for call stack
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)

        # cache includes boundary row/col so dp(i,j) is well-defined everywhere
        cache = [[-1] * (n + 1) for _ in range(m + 1)]

        def dp(i, j):
            if i == m:
                return n - j                    # only inserts left
            if j == n:
                return m - i                    # only deletes left
            if cache[i][j] != -1:
                return cache[i][j]

            if word1[i] == word2[j]:
                cache[i][j] = dp(i + 1, j + 1)
            else:
                cache[i][j] = 1 + min(
                    dp(i + 1, j),               # delete
                    dp(i, j + 1),               # insert
                    dp(i + 1, j + 1),           # replace
                )
            return cache[i][j]

        total = dp(0, 0)

        # ---- Phase 2: rebuild the optimal path once by retracing idnces:
        # ---- cahce stores min numbe rof ops from each idnex so if it matches an action's function call, we know that action ahppend
        steps = []
        i = j = 0
        while i < m and j < n:
            if word1[i] == word2[j]:
                i += 1
                j += 1
            elif cache[i][j] == 1 + dp(i + 1, j):
                steps.append(f"delete  {word1[i]} @ {i}")
                i += 1
            elif cache[i][j] == 1 + dp(i, j + 1):
                steps.append(f"insert  {word2[j]} @ {i}")
                j += 1
            else:
                steps.append(f"replace {word1[i]} -> {word2[j]} @ {i}")
                i += 1
                j += 1

        steps += [f"delete  {word1[k]} @ {k}" for k in range(i, m)]
        steps += [f"insert  {word2[k]} @ {k}" for k in range(j, n)]

        for s in steps:
            print(s)
        return total
