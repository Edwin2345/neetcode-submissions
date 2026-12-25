class Solution:
    #if a tie for lognest palidnrome, return any of them
    #improviemnet, instea dof checkign eveyr sybstirng, we iterate throguh all N indices and expand
    #outword to see if a palndrome can be formed (and store the longest)
    #ened to consider both even and odd palidnromes
    def longestPalindrome(self, s: str) -> str:
        idealL, idealR = 0, 0

        def expandPalindrome(L, R):
            nonlocal idealL, idealR
            #expand outward while still palindorme
            while L >= 0 and R < len(s) and s[L] == s[R]:
                #save the indices of longest plaidnomic substrin
                if (R-L+1) > (idealR - idealL + 1):
                   idealR = R
                   idealL = L
                L -= 1
                R += 1

        for i in range(len(s)):
            #check for odd length palindromes centered at i
            expandPalindrome(i,i)

            #check for even lenght palindromes centered at i,i+1
            expandPalindrome(i,i+1)
          

        return s[idealL : idealR + 1]
 