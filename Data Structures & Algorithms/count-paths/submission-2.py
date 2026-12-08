class Solution:
    #Top down --> cache num of paths at each sqaure
    #start at 0,0 target is (m-1), (n-1)
    #TC: O(m*n) as we calculate at most each sqaure once, 
    #SC: O(m*n) for cache
    def uniquePaths(self, m: int, n: int) -> int:
        cache = {}
        def dfs(r,c):
            #oob
            if r >= m or c >= n:
               return 0
            #found path
            if r == m-1 and c == n-1:
               return 1
            #already computed num paths
            if (r,c) in cache:
               return cache[(r,c)] 

            #otherwise, try going rgith or down
            cache[(r,c)] = dfs(r+1, c) + dfs(r, c+1)
            return cache[(r,c)]
            
        return dfs(0,0)   
        
        