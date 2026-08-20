class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_container = 0
        for i in range(len(heights)):
            for j in range(i+1, len(heights)):
                container_height = min(heights[i],heights[j])
                container_width = j - i
                curr_container = container_height * container_width
                max_container = max(curr_container, max_container)
        
        return max_container
