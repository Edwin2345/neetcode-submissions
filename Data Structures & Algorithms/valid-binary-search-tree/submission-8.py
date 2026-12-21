# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    #carry the max and min when traversing to see if node is valid
    #then update gfor enxt iteration
    #strictly < or >
    #TC: O(N) where N is hnumebr of node, SC: O(N) as call stack is at most height of tree (N worst case)
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(node, minVal, maxVal):
            #base case: null node is valid
            if node is None:
               return True
            #node not in range
            if node.val <= minVal or node.val >= maxVal:
               return False
            
            #recurse to children to check full tree
            return dfs(node.left, minVal, node.val) and dfs(node.right, node.val, maxVal)
        
        return dfs(root, float("-inf"), float("inf"))