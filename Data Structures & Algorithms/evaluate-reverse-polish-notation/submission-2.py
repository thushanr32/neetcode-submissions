class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 1:
            return int(tokens[0])
        else:
            stack = []
            current_eval = 0

            for token in tokens:
                if token != '+' and token != '-' and token != '*' and token != '/':
                    stack.append(token)
                else:
                    s_num = int(stack.pop())
                    f_num = int(stack.pop())

                    if token == '+':
                        current_eval = f_num + s_num
                    elif token == '-':
                        current_eval = f_num - s_num
                    elif token == '*':
                        current_eval = f_num * s_num
                    else:
                        current_eval = int(f_num / s_num)
                    stack.append(current_eval)

            return int(stack[0])