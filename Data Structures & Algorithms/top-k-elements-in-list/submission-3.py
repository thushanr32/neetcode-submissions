class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map = {}
        count = 0
        gathered = []
        for num in nums:
            if num not in hash_map:
                hash_map[num] = 1
            else:
                hash_map[num] += 1
        
        sorted_data = dict(sorted(hash_map.items(), key = lambda item : item[1], reverse = True))
    
        for key in sorted_data:
            if count == k:
                return gathered
            else:
                gathered.append(key)
            count += 1
        return gathered

