# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    # helper function
    def bfsTree(self, root: Optional[TreeNode]):
        if not root:
            return []

        queue = deque([root])
        output = [root.val]

        while queue:
            queue_len = len(queue)
            for _ in range(queue_len):
                node = queue.popleft()

                if node.left:
                    queue.append(node.left)
                    output.append(node.left.val)
                else:
                    output.append(None)

                if node.right:
                    queue.append(node.right)
                    output.append(node.right.val)
                else:
                    output.append(None)

        return output

    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        pTree = self.bfsTree(p)
        qTree = self.bfsTree(q)

        return pTree == qTree
        

            
        
        