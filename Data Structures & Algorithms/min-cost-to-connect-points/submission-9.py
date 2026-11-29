class Solution:
    # undirected grpah, want to form MST
    # can use prims algo with union find to connect all points
    # TC = O(ELOGE) = O(N^2 * logN)
    # SC: O(V+E) for adj lsit = O(N^2)

    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # turn points into adj list undirected:
        adj = defaultdict(list)
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                dist = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                adj[i].append((dist, j))
                adj[j].append((dist, i))

        # pick one node to start
        minHeap = [(0, 0)]
        visited = set()

        # build MST
        minConnectCost = 0
        while len(visited) < len(points) and len(minHeap) > 0:
            # pop smallest edge to unexplroed node
            d1, n1 = heapq.heappop(minHeap)
            if n1 in visited:
                continue

            # add to total connect cost, and mark as visited
            minConnectCost += d1
            visited.add(n1)

            # add all edges from this node to other unexplroed nodes
            for d2, n2 in adj[n1]:
                if n2 not in visited:
                    heapq.heappush(minHeap, (d2, n2))

        return minConnectCost
