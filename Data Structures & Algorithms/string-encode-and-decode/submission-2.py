class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for s in strs:
            output += str(len(s)) + "#" + s
        return output

    def decode(self, s: str) -> List[str]:
        output = []
        i = 0
        str_len = len(s)

        while i < str_len:
            j = i 

            while s[j] != '#':
                j += 1
            read_len = int(s[i:j])
            output.append(s[j+1:j+1+read_len])

            i = j + 1 + read_len
        return output




        