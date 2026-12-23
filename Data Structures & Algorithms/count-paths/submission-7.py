class Solution:
    #start poitn is (0,0), end poitn is (m-1, n-1), can onyl move right (+1 row), or down(+1 column)
    #brute force, make a recusive fucntion that trys both options (can onyl move in 1 direction at a time)
    #TC: O(M*N) as each state (grid square) is comptued at most once
    #SC: O(M*N) for the cahce, call stack is onyl M+N for the path
    def uniquePaths(self, m: int, n: int) -> int:

        cache = [[-1] * n for _ in range(m)]

        def countPaths(r,c):
            #went out of bounds
            if r >= m or c >= n:
               return 0 
            #reached end
            if r == m-1 and c == n-1:
               return 1 
            #already comptued number of unique paths staritng form this index
            if cache[r][c] != -1:
               return cache[r][c] 
            
            #otherwise, number of ways is sum number of ways from each move
            cache[r][c] = countPaths(r+1,c) + countPaths(r,c+1)
            return cache[r][c]
        
        return countPaths(0,0)

        