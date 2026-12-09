class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for x in asteroids:
            if x > 0:
                stack.append(x)
            else:
                while len(stack) > 0 and stack[-1] > 0 and abs(x) > stack[-1]:
                      stack.pop()
                if len(stack) > 0 and stack[-1] == abs(x):
                    stack.pop()
                    continue
                if len(stack) > 0 and stack[-1] > abs(x):
                    continue
                stack.append(x)

        return stack