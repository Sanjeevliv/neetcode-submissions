class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        result = 0

        for i in tokens:
            if i in '+-*/':
                a, b = stack.pop(), stack.pop()
                if i == '+' :
                    result = int(b) + int(a)
                    stack.append(result)
                elif i == '-' :
                    result = int(b) - int(a)
                    stack.append(result)
                elif i == '*' :
                    result = int(b) * int(a)
                    stack.append(result)
                elif i == '/' :
                    result = int(b / a)
                    stack.append(result)
            else:
                stack.append(int(i))
        
        return stack[0]

