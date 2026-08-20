class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return float(1)
        
        if n > 0:
            val = 1
            for i in range(1,n+1):
                val *= x
            return float(val)
        else:
            val = 1
            n = abs(n)
            for i in range(1,n+1):
                val *= x

            return float(1/val)