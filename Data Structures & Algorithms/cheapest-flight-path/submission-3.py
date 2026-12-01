class Solution:
    # run dijstra, as this is SSPP, but keep track of the number of flights aswell in the tuple
    def findCheapestPrice(
        self, n: int, flights: List[List[int]], src: int, dst: int, k: int
    ) -> int:
        # build adj list
        adj = defaultdict(list)
        for srcAirport, dstAirport, price in flights:
            adj[srcAirport].append((price, dstAirport))

        # add the inital airport to heap (totalCost, airPort, numFlights) then run dijstra
        minHeap = [(0, src, 0)]
        visited = set()
        while len(minHeap) > 0:
            # pop form heap, until its to unepxlroed node under the max number of flights
            totalCost, airport, numFlights = heapq.heappop(minHeap)
            state = (airport, numFlights)
            if state in visited or numFlights > k + 1:
                continue

            # mark as visited and see if we reached destingation
            visited.add(state)
            if airport == dst:
                return totalCost

            # add flights to unvisited paths to min heap
            for price, connectingAirport in adj[airport]:
                if (connectingAirport, numFlights + 1) not in visited:
                    heapq.heappush(minHeap, (totalCost + price, connectingAirport, numFlights + 1))

        #no flgiht path found
        return -1
