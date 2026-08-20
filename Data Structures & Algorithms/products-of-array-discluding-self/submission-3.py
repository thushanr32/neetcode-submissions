class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        val_out = []
        for i in range(len(nums)):
            curr_num = nums[i]
            previous_nums = nums[:i]
            forward_nums = nums[i+1:]
            val_out.append(math.prod(previous_nums + forward_nums))
        
        return val_out

        
        