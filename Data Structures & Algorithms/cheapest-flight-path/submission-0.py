class Solution:
    #run dijstra, as this is SSPP, but keep track of the number of flights aswell in the tuple
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        #build adjacency list --> src: [ (totalCost, dst, numFlights=1)]
        adj = defaultdict(list)
        for srcAirport, dstAirport, price in flights:
            adj[srcAirport].append( (price, dstAirport, 1) )

        #add starting point to min heap and use visited set to keep track ofvisited airports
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
            for price, connectedAirport, edgeFlights in adj[airport]:
                if connectedAirport not in visited:
                   heapq.heappush(
                     minHeap,
                     (price + totalCost, connectedAirport, numFlights + edgeFlights)
                   )   

        #no fligth path found
        return -1

