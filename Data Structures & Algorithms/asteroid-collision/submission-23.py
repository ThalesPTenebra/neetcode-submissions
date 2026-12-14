class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        # se x > 0 adiciona no array
        # se negativo, compare com o ultimo elemento do array -> top:
        #   se menor -> nada acontece -> proximo x
        #   se igual -> remove o ultimo elento -> proximo x
        #   se maior -> loop removendo top enquanto for menor que x
        #   se top < 0 -> só adiciona

        stack = []
        
        for x in asteroids:
            add = True

            while stack and stack[-1] > 0 and x < 0:
                if abs(x) < stack[-1]:
                    add = False
                    break
                if abs(x) == stack[-1]:
                    stack.pop()
                    add = False
                    break
                if abs(x) > stack[-1]:
                    stack.pop()

            if add:
                stack.append(x)

        return stack