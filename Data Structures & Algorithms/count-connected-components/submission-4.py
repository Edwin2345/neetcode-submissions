class Solution:
    #use union fidn to find numebr of connected componets
    # there are itially n compoents (nodes) 0 to n-1, 
    #if they share an edge union them (subtracting the numebr of compotnes)
    #TC: effectively O(N + E * 1) = O(N + E) as O(N) to intiialize, and call union E times where eahc union call is roughly O(1)
    #SC: O(N) as we store N vertices in union fidn data structue
    class UnionFind:

        def __init__(self, n):
            self.numComponents = n
            self.rank = [0]*n

            #each node is intial parent of itself
            self.parent = {}
            for i in range(n):
                self.parent[i] = i
        
        #find the root (set representaitonal elemnt) of a node
        def find(self, n):
            # compress by removing intermediate parents iutil we get root (its it own parent)
            if n != self.parent[n]:
               self.parent[n] = self.find(self.parent[n])
            return self.parent[n]

        #union two nodes, to mimize rank
        def union(self, n1, n2):
            #find there roots, if alreayd same compoent return early
            root1, root2 = self.find(n1), self.find(n2)
            if root1 == root2:
               return False

            #update num of compents and union bsed on which ahs lwoer rank
            self.numComponents -= 1
            if self.rank[root1] == self.rank[root2]:
               self.parent[root2] = root1
               self.rank[root1] += 1
            elif self.rank[root2] < self.rank[root1]:
               self.parent[root2] = root1
            else:
               self.parent[root1] = root2
            
            return True

    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf = self.UnionFind(n)

        for srcNode, dstNode in edges:
            uf.union(srcNode, dstNode)
        
        return uf.numComponents
        