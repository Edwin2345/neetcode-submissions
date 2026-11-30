class Solution:
    #run dijstra, as this is SSPP, but keep track of the number of flights aswell in the tuple
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        #build adjacency list --> src: [ (totalCost, dst)]
        adj = defaultdict(list)
        for srcAirport, dstAirport, price in flights:
            adj[srcAirport].append( (price, dstAirport) )

        #add starting point to min heap and use visited set to keep track ofvisited airports
        # (totalCost, airport, numFlights)
        minHeap = [(0,src,0)]
        visited = set()
        while len(minHeap) > 0:
            #pop an edge to an unexplroed airport that is within k+1 flights (k stops)
            #need to mark a node as visited by both the node and the num of flights
            totalCost, airport, numFlights = heapq.heappop(minHeap)
            state = (airport, numFlights)
            if state in visited or numFlights > k+1:
               continue 
            if airport == dst:
               return totalCost
            
            #add edges to other unexplored airports
            visited.add(state)
            for price, connectedAirport in adj[airport]:
                newState = (connectedAirport, numFlights + 1)
                if newState not in visited:
                   heapq.heappush(
                     minHeap,
                     (price + totalCost, connectedAirport, numFlights + 1)
                   )   

        #no fligth path found
        return -1

