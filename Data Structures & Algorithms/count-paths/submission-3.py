class Solution:
    #Bottom up, Base case treat entire bottom row as haivng only 1 valid path
    #next row numPaths = row[c] (down) + row[c+1] (right)
    #final case is row[0] (as thats 0,0)
    #TC: O(m*n) as we calculate at most each sqaure once, 
    #SC: O(m) as only one row used
    def uniquePaths(self, m: int, n: int) -> int:
        row = [1]*n

        #do this for m-1 remaining columns
        for _ in range(m-1):
            for c in range(n-2,-1,-1):
                row[c] = row[c] + row[c+1]
        
        return row[0]

        
        