class Solution:
    def minWindow(self, s: str, t: str) -> str:
        res = ""
        need = defaultdict(int)
        for c in t:
            need[c] += 1
        
        have = defaultdict(int)
        need_int = len(set(t))
        have_int = 0
        l = 0
        for r in range(len(s)):
            if s[r] not in need:
                continue

            have[s[r]] += 1
            
            if have[s[r]] == need[s[r]]:
                have_int += 1
                
            while l <= r and have_int == need_int:
                res = s[l:r + 1] if r - l + 1 < len(res) or res == "" else res
                have[s[l]] -= 1
                if s[l] in need and have[s[l]] < need[s[l]]:
                    have_int -= 1
                l += 1

        return res