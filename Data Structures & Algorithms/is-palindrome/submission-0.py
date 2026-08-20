class Solution:
    def isPalindrome(self, s: str) -> bool:
        c = ''.join(char for char in s if char.isalnum())
        c = c.lower()

        return c == c[::-1]
        