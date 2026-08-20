import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_array = [0 for n in nums]
        postfix_array = [0 for n in nums]

        for i in range(len(nums)):
            pre_arr = nums[:i]
            pre_val = math.prod(pre_arr)

            if i == 0:
                prefix_array[0] = 1
            else:
                prefix_array[i] = pre_val

        for i in range(len(nums)):
            post_arr = nums[i+1:]
            post_val = math.prod(post_arr)

            if i == len(nums) - 1:
                postfix_array[len(nums) - 1] = 1
            else:
                postfix_array[i] = post_val

        print(prefix_array)
        print(postfix_array)
        
        return [x * y for x,y in zip(prefix_array, postfix_array)] 

        