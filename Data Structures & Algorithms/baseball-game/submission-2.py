class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        total = 0
        n = len(operations)

        for i in range(n):
            if operations[i] == "+":
                stack.append(stack[-1] + stack[-2])
            elif operations[i] == "D":
                stack.append(stack[-1] * 2)
            elif operations[i] == "C":
                stack.pop()
            else:
                stack.append(int(operations[i]))
        return sum(stack)
