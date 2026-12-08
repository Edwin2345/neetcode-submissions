class Solution:
    #Bottom up, Base case treat entire bottom row as haivng only 1 valid path
    #next row numPaths = row[c] (down) + row[c+1] (right)
    #final case is row[0] (as thats 0,0)
    #TC: O(m*n) as we calculate at most each sqaure once, 
    #SC: O(n) as only one row of size n columns is used
    def uniquePaths(self, m: int, n: int) -> int:
        #base case: bottom row  is entire num paht 1 as only single path
        row = [1]*n

        #do this for m-1 remaining columns
        for _ in range(m-1):
            for c in range(n-1,-1,-1):
                numPathsBelow = row[c]
                numPathsRight = row[c+1] if c < n-1 else 0
                row[c] = numPathsBelow + numPathsRight
                
        return row[0]

        
        