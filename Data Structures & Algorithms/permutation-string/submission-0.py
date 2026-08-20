class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        L = 0 
        R = 0
        window = R + len(s1)

        while L <= R and R < len(s2):
            if sorted(s1) == sorted(s2[L:window]):
                return True
            else:
                L += 1
                R += 1
                window = R + len(s1)

        return False

            
            
        