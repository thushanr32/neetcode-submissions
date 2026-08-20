class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        my_set = set()
        count = 0
        max_len = 0

        if len(nums) == 0:
            return 0

        for num in nums:
            my_set.add(num)

        for elem in my_set:
            if elem - 1 not in my_set:
                curr = elem
                count = 1
                while curr + 1 in my_set:
                    count += 1
                    curr += 1

            max_len = max(count, max_len)
            
    
        return max_len

        