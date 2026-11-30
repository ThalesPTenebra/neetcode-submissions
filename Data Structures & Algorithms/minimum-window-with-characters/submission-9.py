class Solution:
    def compare(self, have, need):
        for key in need.keys():
            if key not in have or have[key] < need[key]:
                return False
        return True

    def minWindow(self, s: str, t: str) -> str:
        have = defaultdict(int)
        need = defaultdict(int)

        need_count = len(set(t))

        for c in t:
            need[c] += 1
        
        res = ""
        l = 0
        have_count = 0
        for r in range(len(s)):
            if  s[r] not in need.keys():
                continue

            have[s[r]] += 1

            if have[s[r]] == need[s[r]]:
                have_count += 1

            while have_count == need_count:
                if len(res) == 0 or r - l + 1 < len(res):
                    res = s[l:r + 1] 

                if s[l] in need:
                    have[s[l]] -= 1

                    if have[s[l]] < need[s[l]]:
                        have_count -= 1

                l += 1
        return res