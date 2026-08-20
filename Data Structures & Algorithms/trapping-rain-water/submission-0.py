class Solution:
    def trap(self, height: List[int]) -> int:
        maxLeft = len(height) * [0]
        maxRight = len(height) * [0]
        output = len(height) * [0]
        
        max_left = 0
        for i in range(len(height)):
            if i > 0:
                curr_height = height[i-1]
                max_left = max(max_left, curr_height)
                maxLeft[i] = max_left
        
        max_right = 0

        for i in range(len(height) - 2, -1, -1):
            curr_height = height[i+1]
            max_right = max(max_right, curr_height)
            maxRight[i] = max_right
        
        for i in range(len(height)):
            output[i] = max(0,min(maxLeft[i], maxRight[i]) - height[i])
        
        return sum(output)
                
        

        