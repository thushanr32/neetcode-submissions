class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        anagram_map = {}

        # add each char of s into the map
        for c_s in s:
            if c_s not in anagram_map:
                anagram_map[c_s] = 1
            else:
                anagram_map[c_s] += 1
        
        # remove each char of t from the anagram map
        for c_t in t:
            if c_t in anagram_map:
                anagram_map[c_t] -= 1
            else:
                return False
        
        for key in anagram_map:
            if anagram_map[key] != 0:
                return False
        
        return True
