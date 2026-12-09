class Solution:
    def minWindow(self, s: str, t: str) -> str:
        res = ""
        need = defaultdict(int)
        for x in t:
            need[x] += 1
        
        have = defaultdict(int)
        l = 0
        s_need = len(set(t))
        s_have = 0
        for r in range(len(s)):
            if s[r] not in need:
                continue
            
            have[s[r]] += 1
            if have[s[r]] == need[s[r]]:
                s_have += 1
            
            while s_have == s_need:
                res = s[l:r+1] if r - l + 1 < len(res) or res == "" else res
                if s[l] not in need:
                    l += 1
                    continue
                have[s[l]] -= 1
                if have[s[l]] < need[s[l]]:
                    s_have -= 1
                l += 1

        return res