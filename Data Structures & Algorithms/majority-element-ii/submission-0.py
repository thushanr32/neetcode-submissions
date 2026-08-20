class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        hash_map = {}
        output = []

        for num in nums:
            if num not in hash_map:
                hash_map[num] = 1
            else:
                hash_map[num] += 1
        
        for key in hash_map:
            if hash_map[key] > (len(nums) // 3):
                output.append(key)
        
        return output
        