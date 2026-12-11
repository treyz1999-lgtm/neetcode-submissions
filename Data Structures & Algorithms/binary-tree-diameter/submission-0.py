# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        #we will store the max depth we have seen so far in a global
        maxDiameter = [0] #we use array for global scope in python

        def dfs(root):
            #base case: if the node is null
            if not root: 
                return 0 #height is 0

            #otherwise we call dfs on the children
            left, right = dfs(root.left), dfs(root.right)

            #update the max we have seen so far
            maxDiameter[0] = max(maxDiameter[0], left + right)

            #return the height to the parent node
            return 1 + max(left, right)
            
        dfs(root)
        return maxDiameter[0]


            

        