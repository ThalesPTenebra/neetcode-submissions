class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # [4, 1, 0, 7] [2, 2, 1, 1]
        # [0, 1, 4, 7] [1, 2, 2, 1]
        # s = vt + s0 -> 10 4.5 3 3 -> 3
        stack = []
        ordered_arr = []
        for i in range(len(position)):
            ordered_arr.append([position[i], speed[i]])
        ordered_arr.sort()

        for s, v in ordered_arr:
            t = (target - s) / v
            while stack and stack[-1] <= t:
                stack.pop()
            stack.append(t)

        return len(stack)