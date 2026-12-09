class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        lMax, rMax = height[l], height[r]
        area = 0

        while l <= r:
            if lMax < rMax:
                area += max(min(lMax, rMax) - height[l], 0)
                lMax = max(lMax, height[l])
                l += 1
            else:
                area += max(min(lMax, rMax) - height[r], 0)
                rMax = max(rMax, height[r])
                r -= 1
        return area
