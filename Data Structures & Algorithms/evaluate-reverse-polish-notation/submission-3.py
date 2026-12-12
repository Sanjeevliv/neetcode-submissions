class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        #Brute Force
        if len(tokens) <=1:
            return int(tokens[0])

        def add(a, b):
            return int(a) + int(b)
        def sub(a, b):
            return int(a) - int(b)
        def mul(a, b):
            return int(a) * int(b)
        def div(a, b):
            return int(a) / int(b)
        
        arith= {'+': add, 
                '-': sub, 
                '*': mul, 
                '/': div}
        stack = []
        result = 0

        for i in tokens:
            if i in arith:
                result = arith[i](stack[-2], stack[-1])
                stack.pop(), stack.pop()
                stack.append(result)
            else:
                stack.append(i)
        
                
        return int(result)

