class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        elif len(s) == 1:
            return 1
        else:
            L = 0
            R = 0
            len_s = len(s)
            my_set = set()
            longest_s = 0

            while L <= R and R < len_s:
                if s[R] not in my_set:
                    my_set.add(s[R])
                    R += 1
                else:
                    my_set.clear()
                    L += 1
                    R = L
                longest_s = max(len(my_set), longest_s)
                print(longest_s)

        return longest_s
                    



        
        