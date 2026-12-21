# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    #for each node, swap its left and right pointer, root stays same
    #TC: O(N) where N is number of nodes in tree, SC: O(n) for stack
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        stack = []
        cur = root

        while cur or len(stack) > 0:
            #go as left as possible
            while cur:
                stack.append(cur)
                cur = cur.left
            
            #process current node, and swap children to invert
            cur = stack.pop()
            cur.left, cur.right = cur.right, cur.left

            #go right subtree (now on left)
            cur = cur.left

        return root