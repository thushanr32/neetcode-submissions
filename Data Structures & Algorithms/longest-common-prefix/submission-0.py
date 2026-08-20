class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        output = ""
        min_len = len(min(strs, key = len))
        for i in range(0, min_len):
            first_chars = [s_strs[i] for s_strs in strs]
            # print(first_chars)
            all_same = len(set(first_chars)) == 1
            # print(all_same)
            
            if i == 0 and not all_same:
                return ""
                
            if all_same:
                output += first_chars[0]
           
        
        return output