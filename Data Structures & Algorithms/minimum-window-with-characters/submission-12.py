class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = defaultdict(int)
        for c in t:
            need[c] += 1

        have = defaultdict(int)
        l = 0
        counter_t = len(set(t))
        counter_s = 0
        res = ""
        for r in range(len(s)):
            if s[r] not in need:
                continue
            
            have[s[r]] += 1

            if have[s[r]] == need[s[r]]:
                counter_s += 1

            while counter_s == counter_t:
                res = s[l:r + 1] if r - l + 1 < len(res) or res == "" else res
                if s[l] not in have:
                    l += 1
                    continue
                have[s[l]] -= 1
                if have[s[l]] < need[s[l]]:
                    counter_s -= 1
                l += 1
        return res



