class Solution:
    # SSPP as we start at K and want the min time to connect all nodes
    # cna use dijstra with minheap as we have positive weights
    # directed, we keepe a visited set and return -1 if all node not vised
    #TC: O(ELOGV), SC: O(V+E)
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # build adj list, src: [(time, dst)]
        #TC: O(E),  SC: O(V+E)
        adj = defaultdict(list)
        for src, dst, time in times:
            adj[src].append((time, dst))

        # initalize min heap with starting node at tiem 0, and run dijstra
        minHeap = [(0, k)]
        visitedNodes = set()
        minTotalDelay = 0
        #TC: O(E) outerloop as could explore every edge
        while len(minHeap) > 0 and len(visitedNodes) < n:
            # pop an unexplored node
            #TC: O(LOGV) as heap is justNodes
            t1, n1 = heapq.heappop(minHeap)
            if n1 in visitedNodes:
                continue

            # add it to total time and mark as visited
            minTotalDelay = t1
            visitedNodes.add(n1)

            # add edges to unexplored nodes to heap O(LOGV)
            # accumulate the time as you go
            for t2, n2 in adj[n1]:
                if n2 not in visitedNodes:
                    heapq.heappush(minHeap, (t1 + t2, n2))

        return minTotalDelay if len(visitedNodes) == n else -1
