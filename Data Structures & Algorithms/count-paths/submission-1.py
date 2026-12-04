class Solution:
    #start at (0,0), want to get to (m-1, n-1),
    #at each step, we have at most 2 options --> down (+1 to rowIndex) or to right (+1 to colIndex)
    #need to check if at end, if so increment global unique paths, or out of bounds (return)
    #uniqueness is enured as we take 1 of 2 options at a step
    #top down DB, use cahcing on both row and colum, easiest to return numebr fo ways directly in fucntio
    #TC: we compute each grid at most once O(M*N),  SC: O(M*N) space
    def uniquePaths(self, m: int, n: int) -> int:
        cache = {}

        def dfs(r,c):
            #outside of gird
            if r >= m or c >= n:
               return 0
            #found path
            if r == m-1 and c == n-1:
               return 1
            #already computed
            if (r,c) in cache:
               return cache[(r,c)]  
            
            #otherwise, try goign down or right
            cache[(r,c)] = dfs(r+1, c) + dfs(r,c+1)
            return cache[(r,c)]
        
        #start at r=0, c=0
        return dfs(0,0)