class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # [[1: 1], [7: 2]]
        # idx - (stack[i - 1][1]) = 2 * h = 2
        max_area = 0
        stack = []
        
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][0] >= h:
                start = stack[-1][1]
                stack.pop()
            stack.append([h, start])
            for pair in stack:
                z = (i + 1 - pair[1]) * pair[0]
                max_area = max(max_area, z)
        return max_area 