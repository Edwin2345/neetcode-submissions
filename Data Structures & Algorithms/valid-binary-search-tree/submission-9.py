# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    # carry the max and min when traversing to see if node is valid
    # then update gfor enxt iteration
    # strictly < or >
    # TC: O(N) where N is hnumebr of node, SC: O(N) for queue
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # base case
        if root is None:
            return True

        # do bfs storing max and min in a tuple
        q = deque([(root, float("-inf"), float("inf"))])
        while len(q) > 0:
            # validate current node
            node, minVal, maxVal = q.popleft()
            if node.val <= minVal or node.val >= maxVal:
                return False

            # process its children aswell
            if node.left:
                q.append((node.left, minVal, node.val))
            if node.right:
                q.append((node.right, node.val, maxVal))

        return True
