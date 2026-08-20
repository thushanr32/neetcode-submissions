class Solution:
    def validPalindrome(self, s: str) -> bool:
        for i in range(len(s)):
            curr_s_without = s[0:i] + s[i+1:]
            if self.validPalindromeHelper(curr_s_without):
                return True
        
        return False
    
    def validPalindromeHelper(self, s:str) -> bool:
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
        