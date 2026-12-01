class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = set(['+', '-', '*', '/'])
        stack = []

        for token in tokens:
            if token in ops:
                num2 = int(stack.pop())
                num1 = int(stack.pop())
                if token == '+':
                    stack.append(num1 + num2)
                elif token == '-':
                    stack.append(num1 - num2)
                elif token == '*':
                    stack.append(num1 * num2)
                elif token == '/':
                    stack.append(int(float(num1) / num2))
            else:
                stack.append(int(token))
        
        return stack[0]