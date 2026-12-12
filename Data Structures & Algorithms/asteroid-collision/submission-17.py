class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        # 4 -4 3
        # -3 -2 4 -5 5 -5
        # Se pilha vazia -> only adds
        # If new element is > 0 -> only adds
        # If new element < 0 and top is < 0 -> only adds
        # if new element < 0 and top == new element, both delete
        # if new element < 0 and top < new element, delete indefinitive

        # [2,]
        stack = []
        for x in asteroids:
            add = True
            if len(stack) == 0 or x > 0 or (x < 0 and stack[-1] < 0):
                stack.append(x)
                continue
            while stack and stack[-1] < abs(x) and stack[-1] > 0:
                stack.pop()
            if stack and stack[-1] == abs(x):
                stack.pop()
                continue
            if stack and stack[-1] > abs(x):
                add = False

            if add:
                stack.append(x)
            
        return stack