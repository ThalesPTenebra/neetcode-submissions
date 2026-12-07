class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        res = 0

        l = 0
        curr = 0
        for r in range(len(nums)):
            curr += nums[r]
            
            while curr >= target:
                w_size = r - l + 1
                res = w_size if w_size < res or res == 0 else res
                curr -= nums[l]
                l += 1

        return res