class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # [7 1]
        max_area = 0
        stack = []
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][0] >= h:
                deleted = stack.pop()
                start = deleted[1]
            stack.append([h, start])

            for pair in stack:
                max_area = max(max_area, pair[0] * (i + 1 - pair[1]))

        return max_area