# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    # note lsits can be empty, k sorted lsits
    # optimizaiton, fi we merge pairs of 2, and merg the merge, we still get
    # O(NlogK) TC as need to merge up to N nodes logK times,
    # O(1) extra space
    # Assume its fine to mutate inpute array to avoid copying
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        #base case
        if len(lists) == 0:
           return None

        def merge(l1, l2):
            dummy = ListNode()
            cur = dummy

            while l1 and l2:
                if l1.val <= l2.val:
                   cur.next = l1
                   l1 = l1.next
                else:
                   cur.next = l2
                   l2 = l2.next
                cur = cur.next

            if l1:
               cur.next = l1
            elif l2:
               cur.next = l2

            return dummy.next   

        #merge pairs of 2
        listsToMerge = lists
        while len(listsToMerge) > 1:
            mergedLists = []
            for i in range(0, len(listsToMerge), 2):
                l1 = listsToMerge[i]
                l2 = listsToMerge[i+1] if i+1 < len(listsToMerge) else None
                mergedLists.append( merge(l1, l2) )
            listsToMerge = mergedLists

        return listsToMerge[0]
