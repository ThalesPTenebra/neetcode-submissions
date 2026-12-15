class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # 2 1 5 1 5
        # 1 5 3
        # r - l + 1 = 3

        min_sub = float("inf")
        l = 0
        c_sum = 0
        for r in range(len(nums)):
            c_sum += nums[r]
            while c_sum >= target:
                min_sub = min(min_sub, r - l + 1)
                c_sum -= nums[l]
                l += 1

        return min_sub if min_sub != float("inf") else 0