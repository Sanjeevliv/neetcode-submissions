class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        n = len(asteroids)

        for i in range(n):
            stack.append(asteroids[i])
            while len(stack)>=2 and stack[-1] < 0 and stack[-2] > 0:
                if abs(stack[-1]) < abs(stack[-2]):
                    stack.pop(-1)
                elif abs(stack[-1]) > abs(stack[-2]):
                    stack.pop(-2)
                else:
                    stack.pop(), stack.pop()
        return stack
