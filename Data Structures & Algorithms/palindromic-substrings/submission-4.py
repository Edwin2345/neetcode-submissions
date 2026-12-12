class Solution:
    #Optimal, instead of checking every substrign and valdiation inward
    # treat every index as a startin poitn of plaidnrom and expand outward.
    # if L==R at start, odd lenght plandroms only, so also need to do L=i, R = i+1
    # TC: O(N^2) as we iterate throguh N starting indices and expand to at most a paldinrom of lenght N
    # SC: O(1) space
    def countSubstrings(self, s: str) -> int:
        numPalindromes = 0

        def expandPalindromes(L,R):
            nonlocal numPalindromes
            #each time we find a palidnrom form expanding, inc count
            while L >= 0 and R < len(s) and s[L] == s[R]:
                numPalindromes += 1
                L -= 1
                R += 1

         
        for i in range(len(s)):
            #odd lenght substrings (palindrome center is a single character)
            expandPalindromes(i,i)
            #even lenght palindromes (palindrome center is with a pair of equal letters)
            expandPalindromes(i,i+1)

        return numPalindromes 
        