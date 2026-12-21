# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    # run inorder dfs, kths i garenteed to exist but if not we return null
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        cnt = 0
        stack = []
        cur = root

        while cur or len(stack) > 0:
            #go as left as you can
            while cur:
                stack.append(cur)
                cur = cur.left
            
            #pop from stack anf process, --> adjust cna check current count
            cur = stack.pop()
            cnt += 1
            if cnt == k:
               return cur.val

            #go right subtree
            cur = cur.right

        #kth not found, return null
        return None
 