# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    # preorder gives order from root to left subtree to right subtree
    # in order starts with left subtree, then root, then rightsubtre
    # we cna search for the preorder root node in the inorder to get whihc nodes ar eon the lef tor righ subtree
    
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # map inrder noe vlaues to its indices -> makes getting the size of lst O(1) as
        inorderIndexMap = {}
        for i, val in enumerate(inorder):
            inorderIndexMap[val] = i

        def makeTree(preStart, preEnd, inStart, inEnd):
            # base case: reach a null node
            if preStart > preEnd or inStart > inEnd:
                return None

            # make the root --> node whose value is at preStart
            root = TreeNode(preorder[preStart])

            # make its left and righ subtree recusrively, by checkign the size of the left subtree
            lstSize = inorderIndexMap[root.val] - inStart + 1
            root.left = makeTree(preStart + 1, preStart + lstSize - 1, inStart, inStart + lstSize - 1)
            root.right = makeTree(preStart + lstSize, preEnd, inStart + lstSize, inEnd)

            return root

        return makeTree(0, len(preorder) - 1, 0, len(inorder) - 1)
