# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root: #no nodes
            return 0
        
        #if there is a node, then we have depth at least 1 + depth of subtrees
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))