class Solution:
    def isHappy(self, n: int) -> bool:
        sum_d = 0
        my_set = set()

        while n != 1 and n not in my_set:
            my_set.add(n)
            sum_d = 0

            for digit in str(n):
                sum_d += int(digit) ** 2

            n = sum_d

        return  n == 1
        

        