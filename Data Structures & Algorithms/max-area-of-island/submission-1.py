class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_val = 0
        if not grid:
            return max_val

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    curr_dfs = self.dfs(grid, r, c)
                    max_val = max(curr_dfs, max_val)
        
        return max_val

    def dfs(self, grid, i, j):
        # base case: out of bounds or water/visited cell
        if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]) or grid[i][j] != 1:
            return 0

        # mark as visited
        grid[i][j] = 0

        # return area = 1 (this cell) + all 4 directions
        return 1 + self.dfs(grid, i+1, j) + self.dfs(grid, i-1, j) + self.dfs(grid, i, j+1) + self.dfs(grid, i, j-1)

        