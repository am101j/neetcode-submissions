class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ['+', '-', '*', '/']

        for token in tokens:
            if stack and token in operators:
                val2 = int(stack.pop())
                val1 = int(stack.pop())
                if token == '+':
                    res = val1 + val2
                elif token == '-':
                    res = val1 - val2
                elif token == '*':
                    res = val1 * val2
                elif token == '/':
                    res = int(val1 / val2)
                stack.append(res)
            else:
                stack.append(token)
        
        final = int(stack.pop())
        return final