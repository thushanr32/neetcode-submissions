class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        output = [0] * len(temperatures)

        for index, temp in enumerate(temperatures):
            while stack and stack[-1][0] < temp:
                prev_temp, prev_temp_ind = stack.pop()
                output[prev_temp_ind] = index - prev_temp_ind
            stack.append((temp, index))

        return output 
