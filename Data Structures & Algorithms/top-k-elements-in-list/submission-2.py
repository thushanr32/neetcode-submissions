class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map = [[] for _ in range(len(nums) + 1)]
        count_tracker = {}
        
        # 1. Count frequency of each number
        for num in nums:
            count_tracker[num] = count_tracker.get(num, 0) + 1

        # 2. Populate freq_map buckets: index = frequency
        for num, freq in count_tracker.items():
            freq_map[freq].append(num)
        
        out = []

        # 3. Iterate freq_map backwards, collect top k frequent elements
        for freq in range(len(freq_map) - 1, 0, -1):
            for num in freq_map[freq]:
                out.append(num)
                if len(out) == k:
                    return out
