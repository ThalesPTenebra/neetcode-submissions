class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        data = []
        for x in range(len(position)):
            data.append([position[x], speed[x]])
        data.sort(reverse=True)
        for i in range(len(position)):
            t = (target - data[i][0]) / data[i][1]
            if stack and stack[-1] >= t:
                continue
            stack.append(t)
        return len(stack)