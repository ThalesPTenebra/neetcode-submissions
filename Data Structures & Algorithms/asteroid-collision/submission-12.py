class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
                
        for x in asteroids:
            add = True
            while stack and stack[-1] > 0 and x < 0:
                if stack[-1] < abs(x):
                    stack.pop()
                    continue
                if stack[-1] == abs(x):
                    stack.pop()
                    add = False
                    break
                    # Nao adiciona na pilha
                if stack[-1] > abs(x):
                    add = False
                    break
                    # Nao adiciona na pilha
            if add:
                stack.append(x)
        return stack