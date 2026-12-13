class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        A = set(nums)
        longest = 0

        for n in nums:
            if n - 1 in A:
                continue

            i = n
            while i + 1 in A:
                i += 1
            longest = max(longest, i - n + 1)
        return longest
            
