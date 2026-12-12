class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []

        for i, t in enumerate(temperatures):
            if len(stack) == 0:
                stack.append([t,i])
                continue
            while stack and stack[-1][0] < t:
                top = stack.pop()
                res[top[1]] = i - top[1]
            stack.append([t, i])


        return res