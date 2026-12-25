class Solution:
    # SSP problem where the price are weights, so use dijstra.
    # at most K stops means you can have k+1 flights from src
    # modify dijstra so we track number of flights in a tuple, and use a tuple of (airport, numFlgiths) to track if
    # a path is alreayd visted
    def findCheapestPrice(
        self, n: int, flights: List[List[int]], src: int, dst: int, k: int
    ) -> int:
        # build adjacency list
        adj = defaultdict(list)
        for from_i, to_i, price_i in flights:
            adj[from_i].append((price_i, to_i))

        # initialize min heap with starting airpot (price, airport, numflights)
        min_heap = [(0, src, 0)]
        visited = set()

        while len(min_heap) > 0:
            # pop a path to an unxpeloed airporth wthin k stops
            price, airport, numFlights = heapq.heappop(min_heap)
            if numFlights > k + 1:
                continue
            if (numFlights, airport) in visited:
                continue

            # if we found a path to destination, returnt he final cost
            if airport == dst:
                return price

            # otherwise mark as visited, and add to heap othe runvisted paths to airports
            visited.add((numFlights, airport))
            for price2, airport2 in adj[airport]:
                if (numFlights + 1, airport2) not in visited:
                    heapq.heappush(min_heap, (price + price2, airport2, numFlights + 1))
        
        #no flight path found
        return -1
