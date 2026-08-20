class Solution:
    def countBits(self, n: int) -> List[int]:
        output = []
        for i in range(n+1):
            binary_string = f"{i:b}"
            output.append(binary_string.count('1'))
        
        return output
        
        