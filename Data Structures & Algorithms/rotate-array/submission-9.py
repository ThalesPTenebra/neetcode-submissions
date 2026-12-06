class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def inv(l, r):
            while l < r:
                aux = nums[l]
                nums[l] = nums[r]
                nums[r] = aux
                l += 1
                r -= 1
        
        k = k % len(nums)
        inv(0, len(nums) - 1)
        inv(0, k - 1)
        inv(k, len(nums) - 1)