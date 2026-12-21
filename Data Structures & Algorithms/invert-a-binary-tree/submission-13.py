# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    #for each node, swap its left and right pointer, root stays same
    #TC: O(N) where N is number of nodes in tree, SC: O(N) for call stack
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        #base case: null tree
        if root is None:
           return root 
        
        #swap children of current node
        root.left, root.right = root.right, root.left
       
        #recurse to LST and RST and return cur node
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root
        