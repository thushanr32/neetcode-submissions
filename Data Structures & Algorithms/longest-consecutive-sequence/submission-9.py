class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        cons_set = set()
        max_count = 0
        count = 0

        if len(nums) == 0:
            return max_count

        for num in nums:
            if num not in cons_set:
                cons_set.add(num)
        
        lst_cons_set = list(sorted(cons_set))

        for i in range(1, len(lst_cons_set)):
            if lst_cons_set[i] - lst_cons_set[i-1] == 1:
                count += 1
            else:
                count = 0
            max_count = max(count, max_count)

        return max_count + 1
            

