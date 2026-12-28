class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # [[1, 0], [2, 2]]
        # i = 2
        stack = []
        max_area = 0

        for idx, height in enumerate(heights):
            start_idx = idx
            while stack and stack[-1][0] >= height:
                deleted = stack.pop()
                start_idx = deleted[1]
                area = deleted[0] * (idx - deleted[1])
                max_area = max(max_area, area)

            stack.append([height, start_idx])

        for pair in stack:
            area = (idx + 1 - pair[1]) * pair[0]
            max_area = max(max_area, area)
        return max_area