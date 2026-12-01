class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        have = set()
        l = 0
        for r in range(len(nums)):
            if r - l > k:
                have.remove(nums[l])
                l += 1
            
            if nums[r] in have:
                return True
            have.add(nums[r])
        return False