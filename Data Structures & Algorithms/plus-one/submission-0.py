class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        curr_val = 0
        p = 0
        
        for index in range(len(digits)-1, -1, -1):
            curr_val += (10 ** p) * digits[index]
            print(curr_val)
            p += 1
        
        curr_val += 1

        return [int(d) for d in str(curr_val)]

        