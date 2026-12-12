class Solution:
    #DP: instead of iteratign everythign substring stirng and valdianing inwards
    #take each index as a starting point, and expand whiel a palindrome cna still be fromed
    # If you start with L,R equal, == only chekc oddd substring, if they are side by side, only check even substrigns

    #TC: O(N^2) as we iterate throguh each of N startign indices and exoa nd to at most a plaidorm of size N (twice once for odd, once for even)
    #SC: O(1) extra space (not includign copying final answer) as jsut maniupluting poitns
    def longestPalindrome(self, s: str) -> str:

        largestPalindrome = ""
        def expandPalindrome(L,R):
            nonlocal largestPalindrome

            while L >= 0 and R < len(s) and s[L] == s[R]:
                if len(largestPalindrome) < R-L+1:
                   largestPalindrome = s[L:R+1]
                L -= 1
                R += 1

        for i in range(len(s)):
            #odd length substring (palindrome center is a single character)
            expandPalindrome(i,i)
            #even lenght sbustring (palindrome center is a pair of equal letters)
            expandPalindrome(i,i+1)
        
        return largestPalindrome 

        