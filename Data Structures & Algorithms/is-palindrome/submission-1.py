class Solution:
    def isPalindrome(self, s: str) -> bool:
        c = ''.join(char for char in s if char.isalnum())
        c = c.lower()

        L = 0
        R = len(c) - 1

        while L <= R:
            if c[L] != c[R]:
                return False
            L += 1
            R -= 1
        
        return True
        