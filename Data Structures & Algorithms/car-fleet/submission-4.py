class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # s0 = [0,1,4,7] v = [1,2,2,1] s = 10  
        # s = s0 + vt -> t = (s - s0)/v
        # [10,4.5,3]

        sorted = []
        for i in range(len(position)):
            sorted.append([position[i], speed[i]])
        sorted.sort()

        stack = []
        for i in range(len(sorted)):
            t = (target - sorted[i][0]) / sorted[i][1]
            while stack and stack[-1] <= t:
                stack.pop()
            stack.append(t)
        
        return len(stack)