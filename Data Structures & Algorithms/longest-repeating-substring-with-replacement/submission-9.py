class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        chars = set(s)        
        longest = 0
        
        for c in chars:
            l = 0
            counter = 0
            for r in range(len(s)):
                if s[r] == c:
                    counter += 1
                
                while r - l + 1 > counter + k:
                    if s[l] == c:
                        counter -= 1
                    l += 1

                longest = max(longest, r - l + 1)
        return longest