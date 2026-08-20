class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        output = len(temperatures) * [0]

        for i in range(len(temperatures)):
            for j in range(i+1, len(temperatures)):
                if temperatures[j] > temperatures[i]:
                    output[i] = j - i
                    break

        return output                
        