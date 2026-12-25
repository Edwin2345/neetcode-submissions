class Solution:
    #improvment, tke an index as starting point, and try to expand outwards to find all
    #need to consider both odd lenght and even length
    def countSubstrings(self, s: str) -> int:
        numPalindromes = 0

        def expandPalindrome(L,R):
            nonlocal numPalindromes
            while L >= 0 and R < len(s) and s[L] == s[R]:
               numPalindromes += 1
               L -= 1
               R += 1 

        for i in range(len(s)):
            #find all odd lenght palindromes with center at index i
            expandPalindrome(i,i)

            #find all even lenght palindormes with center at i, i+1
            expandPalindrome(i,i+1)
            
            
        return numPalindromes
        