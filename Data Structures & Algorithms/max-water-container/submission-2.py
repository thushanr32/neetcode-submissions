class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L = 0
        R = len(heights) - 1
        max_area = 0

        while L <= R:
            left_height = heights[L]
            right_height = heights[R]

            curr_area = min(left_height, right_height) * (R - L)
            max_area = max(curr_area, max_area)

            if left_height <= right_height:
                L += 1
            else:
                R -= 1
        
        return max_area

        