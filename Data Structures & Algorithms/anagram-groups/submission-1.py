from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = {}
        for e_str in strs:
            key = ''.join(sorted(e_str))
            if key in hash_map:
                hash_map[key].append(e_str)
            else:
                hash_map[key] = [e_str]

        return list(hash_map.values())

        # act -> act
        # opts -> pots
        # opts -> tops
        # act -> cat
        # opts -> stop
        # aht -> hat
        


        



        