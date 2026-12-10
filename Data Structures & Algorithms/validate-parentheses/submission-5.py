class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapBrackets = {')' : '(',
                       '}' : '{',
                       ']' : '['}

        for char in s:
            if char == '(' or char == '[' or char == '{':
                    stack.append(char)
            elif char and mapBrackets:
                if stack and stack[-1] == mapBrackets[char]:
                    stack.pop()
                else:
                    return False
        if stack:
            return False
        else:
            return True

            