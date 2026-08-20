class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_map = {}

        for s_i in s:
            if s_i not in hash_map:
                hash_map[s_i] = 1
            else:
                hash_map[s_i] += 1

        print(hash_map)
        
        for t_i in t:
            if t_i in hash_map:
                hash_map[t_i] -= 1
            else:
                return False
        
        for key in hash_map:
            if hash_map[key] != 0:
                return False

        return True
        