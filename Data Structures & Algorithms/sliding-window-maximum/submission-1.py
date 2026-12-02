from collections import deque

class Solution:
    # 2 1
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        maxS = []

        queue = deque()

        l = 0
        for r in range(len(nums)):
            while len(queue) >= 1 and queue[-1] < nums[r]:
                queue.pop()

            queue.append(nums[r])

            if r - l + 1 == k:
                maxS.append(queue[0])
                if queue[0] == nums[l]:
                    queue.popleft()
                l += 1

        return maxS

