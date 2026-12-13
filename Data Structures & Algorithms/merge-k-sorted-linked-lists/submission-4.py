# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:  
    #note lsits can be empty
    #optimizaiton, use min heap to store the smallest node, 
    #pop smallest, add to list, and add next ndoe
    #TC: O(K + NlogK), SC: O(K) for heap
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        #initalize min heap by takign he inital node of evry list (k of them)
        #O(K) as heapify
        minHeap = []
        for lstIndex, lst in enumerate(lists):
            if not lst:
               continue 
            minHeap.append( (lst.val, lstIndex, lst) )
        heapq.heapify(minHeap)

        #loop repeats N times for N total nodes
        dummy = ListNode()
        cur = dummy
        while len(minHeap) > 0:
            #get smalelst node and add to merged list-> logK
            _, lstIndex, node = heapq.heappop(minHeap)
            cur.next = node

            #replsih with next ndoe in list if applciable -> log K
            if node.next:
               heapq.heappush(minHeap, (node.next.val, lstIndex, node.next))
            cur = cur.next

        return dummy.next
                   

              