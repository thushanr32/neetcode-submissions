class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.hash_map = {}  # key: TreeNode, value: height from that node

        def process(node):
            if not node:
                return

            # Store the height of the current node
            self.hash_map[node] = pathLength(node)

            # Traverse left and right
            process(node.left)
            process(node.right)

        def pathLength(node):
            if not node:
                return 0
            return 1 + max(pathLength(node.left), pathLength(node.right))

        # Run DFS to fill the hash_map
        process(root)

        # Now compute max diameter
        diameter = 0
        for node in self.hash_map:
            left = self.hash_map.get(node.left, 0)
            right = self.hash_map.get(node.right, 0)
            diameter = max(diameter, left + right)

        return diameter
