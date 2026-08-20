class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_map = {}
        output = []

        for num in nums:
            if num not in nums_map:
                nums_map[num] = 1
            else:
                nums_map[num] += 1
        
        sorted_dict = dict(sorted(nums_map.items(), key=lambda item: item[1], reverse=True))
        
        sorted_dict = list(sorted_dict.keys())

        return sorted_dict[0:k]
        