class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        alph = set(s)
        for c in alph:
            count = 0
            l = 0
            for r in range(len(s)):
                if c == s[r]:
                    count += 1
                
                while count + k < r - l + 1:
                    if s[l] == c:
                        count -= 1
                    l += 1
                res = max(res, r - l + 1)
        return res