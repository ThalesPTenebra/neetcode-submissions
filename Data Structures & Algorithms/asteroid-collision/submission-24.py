class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        # 
        for ast in asteroids:
            if ast > 0:
                stack.append(ast)
                continue
            add = True
            while stack and stack[-1] > 0:
                if stack[-1] < abs(ast):
                    stack.pop()
                elif stack[-1] == abs(ast):
                    stack.pop()
                    add = False
                    break
                else:
                    add = False
                    break
            if add:
                stack.append(ast)
        return stack
