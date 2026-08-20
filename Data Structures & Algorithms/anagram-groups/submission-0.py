class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = {}
        for e_str in strs:
            if ''.join(sorted(e_str)) not in hash_map:
                hash_map[''.join(sorted(e_str))] = [e_str]
            else:
                hash_map[''.join(sorted(e_str))].append(e_str)
        
        return list(hash_map.values())






