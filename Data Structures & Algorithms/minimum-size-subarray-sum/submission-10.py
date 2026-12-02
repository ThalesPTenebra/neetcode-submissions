class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        c_sum = 0
        min_size = float('inf')
        l = 0
        for r in range(len(nums)):
            c_sum += nums[r]
            while c_sum >= target:
                if r - l + 1 < min_size:
                    min_size = r - l + 1
                c_sum -= nums[l]
                l += 1
        return min_size if min_size != float('inf') else 0

