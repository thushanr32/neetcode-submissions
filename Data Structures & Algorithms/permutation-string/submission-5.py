class Solution:
    def checkHelper(self, s1, s2):
        s1_map = {}
        s2_map = {}

        for c in s1:
            if c not in s1_map:
                s1_map[c] = 1
            else:
                s1_map[c] += 1

        for c in s2:
            if c not in s2_map:
                s2_map[c] = 1
            else:
                s2_map[c] += 1
        
        if s1_map == s2_map:
            return True


    def checkInclusion(self, s1: str, s2: str) -> bool:
        L = 0 
        R = 0
        window = R + len(s1)

        while L <= R and R < len(s2):
            if self.checkHelper(s1, s2[L:window]):
            # if sorted(s1) == sorted(s2[L:window]):
                return True
            else:
                L += 1
                R += 1
                window = R + len(s1)

        return False

            
            
        