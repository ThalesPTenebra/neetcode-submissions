class Solution:
    def minWindow(self, s: str, t: str) -> str:
        res = ""
        need = defaultdict(int)
        for c in t:
            need[c] += 1
        have = defaultdict(int)
        s_t = len(set(t))
        s_s = 0

        l = 0
        for r in range(len(s)):
            have[s[r]] += 1

            if have[s[r]] == need[s[r]]:
                s_s += 1

            if r - l + 1 < len(t):
                continue
            
            while s_s == s_t:
                if res == "" or len(res) > r - l + 1:
                    res = s[l:r + 1]

                have[s[l]] -= 1
                if have[s[l]] < need[s[l]]:
                    s_s -= 1
                l += 1

        return res