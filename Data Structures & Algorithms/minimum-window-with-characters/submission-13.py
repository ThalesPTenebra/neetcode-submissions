
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = defaultdict(int)
        for c in t:
            need[c] += 1

        have = defaultdict(int)
        l = 0
        counter_t = len(need)
        counter_s = 0

        res = ""
        min_len = float("inf")
        res_l = 0

        for r in range(len(s)):
            if s[r] not in need:
                continue

            have[s[r]] += 1

            if have[s[r]] == need[s[r]]:
                counter_s += 1

            while counter_s == counter_t:
                if r - l + 1 < min_len:
                    min_len = r - l + 1
                    res_l = l

                if s[l] not in need:
                    l += 1
                    continue

                have[s[l]] -= 1

                if have[s[l]] < need[s[l]]:
                    counter_s -= 1

                l += 1

        return s[res_l:res_l + min_len] if min_len != float("inf") else ""
