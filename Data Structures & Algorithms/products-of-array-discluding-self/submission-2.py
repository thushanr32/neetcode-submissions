class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre_comp = 1
        count_zero = 0
        pre_spec = 1
        out = []

        for num in nums:
            if num == 0:
                count_zero += 1
            pre_comp *= num

        for num in nums:
            if num == 0:
                num = 1
            pre_spec *= num
        
        for i in range(len(nums)):
            if count_zero > 1:
                out = ([0] * len(nums))
                return out
            elif count_zero == 1:
                if nums[i] != 0:
                    out.append(pre_comp // nums[i])
                else:
                    if nums[i] == 0:
                        nums[i] = 1
                        out.append(pre_spec // nums[i])
            else:
                out.append(pre_spec // nums[i])
        
        return out
        