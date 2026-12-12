class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = defaultdict(int)
        count[0] = 1
        counter = 0
        c_sum = 0
        for x in nums:
            c_sum += x            
            diff = c_sum - k
            if diff in count:
                counter += count[diff]
            count[c_sum] += 1
        return counter
        
