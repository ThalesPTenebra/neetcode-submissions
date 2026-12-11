class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # [1,4,1,2,1,0,0]
        # [[40,5][28,6]]

        res = [0] * len(temperatures)
        stack = []
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                res[stack[-1][1]] = i - stack[-1][1]
                stack.pop()
            stack.append([t,i])
        return res