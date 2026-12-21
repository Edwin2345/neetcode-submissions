# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#idea recursively iterate throguh root tree 
#see if trees rooted atcur node and subroot are same tree
#TC: O(N*M) where N is number of nodes in main tree (root), and M is number of nodes in subRoot tree
#SC: O(M) for call stack
class Solution:   
    def sameTree(self, root1, root2):
        if root1 is None and root2 is None:
           return True
        if root1 is None or root2 is None:
           return False
        if root1.val != root2.val:
           return False

        return self.sameTree(root1.left, root2.left) and self.sameTree(root1.right, root2.right)  


    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #base case: at leats 1 node is null
        if root is None and subRoot is None:
           return True
        if root is None or subRoot is None:
           return False

        #check if current node is identical tree to subRoot
        if self.sameTree(root, subRoot):
           return True

        #otherwise, check children to see if they are identical to subTree
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        
        