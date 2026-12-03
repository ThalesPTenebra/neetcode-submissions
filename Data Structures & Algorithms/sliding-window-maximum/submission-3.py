from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # Set sliding window
        res = []
        queue = deque()

        l = 0
        for r in range(len(nums)):
            if r - l + 1 > k:
                if len(queue) > 0 and nums[l] == queue[0]:
                    queue.popleft()
                l += 1

            
            while len(queue) > 0 and nums[r] > queue[-1]:
                queue.pop()
            queue.append(nums[r])

            if r - l + 1 == k:
                res.append(queue[0])
                
            

            
        return res
