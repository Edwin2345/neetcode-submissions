# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    #for each node, swap its left and right pointer, root stays same
    #TC: O(N) where N is number of nodes in tree, SC: O(N) for the queue
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        #base case: null tree
        if root is None:
           return root

        #run bfs
        q = deque([root])
        while len(q) > 0:
            #process current node and swap its left and right children
            node = q.popleft()
            node.left, node.right = node.right, node.left

            #add left and right children to invert awell
            if node.left:
               q.append(node.left)
            if node.right:
               q.append(node.right)
        
        #return root of inverted tree
        return root