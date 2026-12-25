class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # [38, 36, 35, 40]
        # [38, 1] [40, 5]
        # 5 - 1 coloca no idx do 1 -> 4

        res = [0] * len(temperatures)
        stack = []

        for idx, temp in enumerate(temperatures):
            while stack and stack[-1][0] < temp:
                curr = stack.pop()
                res[curr[1]] = idx - curr[1]
            stack.append([temp, idx])
        return res