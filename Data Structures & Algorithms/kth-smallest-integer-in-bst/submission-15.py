# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    # is
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        cnt = 0
        def dfs(node):
            nonlocal cnt
            # base case: empty tree
            if node is None:
                return node

            # check left side for kth node
            leftVal = dfs(node.left)
            if leftVal is not None:
                return leftVal

            # check if current node is kth
            cnt += 1
            if cnt == k:
                return node.val

            # check right side
            rightVal = dfs(node.right)
            if rightVal is not None:
                return rightVal

        return dfs(root)
