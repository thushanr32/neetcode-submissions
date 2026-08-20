class Solution:
    def isValid(self, s: str) -> bool:
        if s[0] == ')' or s[0] == '}' or s[0] == ']':
            return False
        else:
            stack = []

            for c_s in s:
                if c_s == '(' or c_s == '[' or c_s == '{':
                    stack.append(c_s)
                else:
                    if len(stack) >= 1:
                        if stack[-1] == '{' and c_s == '}':
                            stack.pop()
                        elif stack[-1] == '[' and c_s == ']':
                            stack.pop()
                        elif stack[-1] == '(' and c_s == ')':
                            stack.pop()
                        else:
                            return False

            return len(stack) == 0


        