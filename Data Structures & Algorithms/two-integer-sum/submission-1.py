class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_map = {}

        for index, elem in enumerate(nums):
            if target - elem not in nums_map:
                nums_map[elem] = index
            else:
                return [nums_map[target-elem], index]
