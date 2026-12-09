class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)

        # 40:5,38:1,36:3,35:4,30:2,30:0,28:6

        stack = []
        for i, t in enumerate(temperatures):
            if len(stack) == 0:
                stack.append([t,i])
                continue
            while len(stack) > 0 and stack[-1][0] < t:
                res[stack[-1][1]] = i - stack[-1][1]
                stack.pop()
            stack.append([t, i])
    
        
        return res