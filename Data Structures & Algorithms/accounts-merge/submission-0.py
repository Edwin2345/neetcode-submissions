class Solution:
    #can merge an account if they have a common email
    #accounts that have a commmon email will have same name
    #map email to account index, if the same email maps to mulitple accounts, union the accounts
    #then for every email, look up its accoutn anme in union find, add it and merge
    class UnionFind:
        def __init__(self,n):
            self.rank = [0]*n
            self.parent = {}
            for i in range(n):
                self.parent[i] = i
        
        def find(self, i):
            if i != self.parent[i]:
               self.parent[i] = self.find(self.parent[i])
            return self.parent[i]

        def union(self, i, j):
            rootI, rootJ = self.find(i), self.find(j)
            if rootI == rootJ:
               return False
            
            if self.rank[rootI] == self.rank[rootJ]:
               self.parent[rootJ] = rootI
               self.rank[rootI] += 1
            elif self.rank[rootJ] < self.rank[rootI]:
               self.parent[rootJ] = rootI
            else: 
               self.parent[rootI] = rootJ

            return True  
          
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        #map emails to account indices
        emailToAcc = defaultdict(list)
        for i,acc in enumerate(accounts):
            for j in range(1, len(acc)):
                email = acc[j]
                emailToAcc[email].append(i)
               
        #iterate throguh emails, union accounts that share an email
        uf = self.UnionFind(len(accounts))
        for _, accIndices in emailToAcc.items():
            for j in range(1,len(accIndices)):
                uf.union(accIndices[0], accIndices[j])
        
        #build merged accounts dict (account index to emails)
        mergedAccounts = defaultdict(list)
        for email,accIndices in emailToAcc.items():
            accIndex = uf.find(accIndices[0])
            mergedAccounts[accIndex].append(email)
        
        #collect in final form, sorted on email
        res = []
        for accIndex, emails in mergedAccounts.items():
            res.append([accounts[accIndex][0]] + sorted(emails))
        return res



        