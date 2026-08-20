# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return False
        
        def dfs(node, lower, upper):
            node_val = node.val

            if not (lower < node_val < upper):
                return False
            
            if node.left:
                left = dfs(node.left, lower, node_val)
            else:
                left = True 
            
            if node.right:
                right = dfs(node.right, node_val, upper)
            else:
                right = True
            
            return left and right

        return dfs(root, float('-inf'), float('inf'))


