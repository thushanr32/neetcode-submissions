class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_map = {}

        for char_s in s:
            if char_s not in hash_map:
                hash_map[char_s] = 1
            else:
                hash_map[char_s] += 1
        
        for char_t in t:
            if char_t in hash_map:
                hash_map[char_t] -= 1
            else:
                return False
        
        for key in hash_map:
            if hash_map[key] > 0:
                return False
        
        return True
            
