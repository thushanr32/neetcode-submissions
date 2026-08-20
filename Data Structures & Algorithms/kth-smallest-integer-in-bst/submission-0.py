# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # naive solution
        output = []
        res = self.bfs(root,output)
        res = sorted(res)
        return res[k-1]

    def bfs(self, node, output):
        if not node:
           return
        
        queue = deque([root])
        while queue:
            elem = queue.popleft()

            output.append(elem.val)
            
            if elem.left:
                queue.append(elem.left)
            if elem.right:
                queue.append(elem.right)

        return output
        

        