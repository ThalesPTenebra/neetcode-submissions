class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        q = deque()
        l = 0
        # [1,0]
        for r in range(len(nums)):
            while len(q) > 0 and nums[r] > q[-1]:
                q.pop()
            q.append(nums[r])

            if r - l + 1 == k:
                res.append(q[0])
                if q[0] == nums[l]:
                    q.popleft()
                l += 1

        return res