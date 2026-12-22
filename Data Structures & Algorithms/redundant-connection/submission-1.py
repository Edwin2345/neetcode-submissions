class Solution:
    #problem: one of the edges in list make cycle in graph --> means that kit conencts lready connected compoents
    #run union on all edges from firs tto alst edge, where we return false ise the dege thats redundant
    class UnionFind:
        def __init__(self, n):
            self.rank = [0]*(n+1) #edges 1 to n
            self.parent = {}
            for i in range(1,n+1):
                self.parent[i] = i
        
        #find the root of the component ontaining n
        #compress itnermediary parents until we reach root
        def find(self, n):
            if n != self.parent[n]:
               self.parent[n] = self.find(self.parent[n])
            return self.parent[n]
        
        #union two ndoes to be part of smae compoentn
        def union(self, n1, n2):
            root1, root2 = self.find(n1), self.find(n2)
            #nodes already connected --> found redundant edge
            if root1 == root2:
               return False 
            
            #union to mimize the size of each component tree
            if self.rank[root1] == self.rank[root2]:
               self.parent[root2] = root1
               self.rank[root1] += 1
            elif self.rank[root2] < self.rank[root1]:
               self.parent[root2] = root1
            else:
               self.parent[root1] = root2  

            return True

    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        #lenght of edges == number of nodes in this problem
        uf = self.UnionFind(len(edges))

        #initerate throguh edges and try to connect nodes
        #if ndoes were already conenct -> union returns false, foudnr edundant edge
        for n1,n2 in edges:
            if not uf.union(n1, n2):
               return [n1,n2] 

        