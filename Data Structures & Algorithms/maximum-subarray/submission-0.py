class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = nums[0]
        curr_sum = nums[0]
        # if its 2 -> 2, if its -3 > (-3, -3 + 2) -> (-3, -1) => -1
        for n in nums[1:]:
            curr_sum = max(n, curr_sum + n)
            max_sum = max(max_sum, curr_sum)
        
        return max_sum
        
        