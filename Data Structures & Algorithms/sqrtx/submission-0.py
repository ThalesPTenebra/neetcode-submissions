class Solution:
    def mySqrt(self, x: int) -> int:
        l, r = 0, x
        while l <= r:
            m = (l + r) // 2
            pow = m * m
            if pow > x:
                r = m - 1
            elif pow < x:
                l = m + 1
            else:
                return int(m)
        return int(r)