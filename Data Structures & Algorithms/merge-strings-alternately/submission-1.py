class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        output = ""
        if len(word1) == len(word2):
            for i in range(len(word1)):
                output += word1[i] + word2[i]
        elif len(word2) > len(word1):
            for i in range(len(word1)):
                output += word1[i] + word2[i]
            output += word2[len(word1):]
        else:
            for i in range(len(word2)):
                output += word1[i] + word2[i]
            output += word1[len(word2):]

        return output