class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # [4,1,0,7] [2,2,1,1] t=10
        # [0,1,4,7] [1,2,2,1]
        # S = S0 + vt
        # (target - S0) / v = t
        # Tendo o t, merge com pilha monotonica e retorna o len disso

        s_v = []
        for i in range(len(position)):
            s_v.append([position[i], speed[i]])

        s_v.sort(reverse=True)
        stack = []
        for s, v in s_v:
            t = (target - s) / v
            if stack and stack[-1] >= t:
                continue
            stack.append(t)


        return len(stack)