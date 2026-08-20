class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map = {}

        for num in nums:
            if num not in hash_map:
                hash_map[num] = 1
            else:
                hash_map[num] += 1
        
        sorted_hash_map = dict(sorted(hash_map.items(), key = lambda item : item[1], reverse = True))

        return list(sorted_hash_map.keys())[:k]
        
        