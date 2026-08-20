class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = {}

        for s in strs:
            sorted_str = "".join(sorted(s))
            if sorted_str in hash_map:
                hash_map[sorted_str].append(s)
            else:
                hash_map[sorted_str] = [s]
        
        return list(hash_map.values())


            

            



        