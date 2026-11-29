class Solution:
    # undirected grpah, want to form MST
    # can use kruskals algo with union find to connect all points
    # need to sort all possible edges by manhattan distance, the uf.union them --> will alwasy be able to connect
    # total cost vairable, loop until num components is 1
    # TC = O(ELOGE) = O(N^2 * logN)
    # SC: O(V+E) for adj lsit = O(N^2)
    class UnionFind:
        def __init__(self, n):
            self.numComponents = n
            self.rank = [0]*n
            self.parent = [i for i in range(n)]

        def find(self, i):
            if i != self.parent[i]:
               self.parent[i] = self.find(self.parent[i])
            return self.parent[i]

        def union(self, i, j):
            rootI, rootJ = self.find(i), self.find(j)
            #alreayd unioned
            if rootI == rootJ:
               return False 
            
            if self.rank[rootI] == self.rank[rootJ]:
               self.parent[rootJ] = rootI
               self.rank[rootI] += 1
            elif self.rank[rootJ] < self.rank[rootI]:
               self.parent[rootJ] = rootI
            else:
               self.parent[rootI] = rootJ   

            self.numComponents -= 1
            return True  

    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # turn points into list of edges (all possible between), undirected
        # sort edges based on dist (ELOGE)
        edges = []
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                dist = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                edges.append((dist, i, j))
                edges.append((dist, j, i)) 
        edges.sort()

        #union the nodes based on the edges, if able to, add that cost
        uf = self.UnionFind(len(points)) #O(V)
        minConnectCost = 0
        for dist,src,dst in edges: #O(E)
            if uf.union(src,dst):
               minConnectCost += dist
            if uf.numComponents == 1:
               return minConnectCost
        
        #only 1 point
        return 0

