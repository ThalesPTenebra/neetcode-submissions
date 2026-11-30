class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        need = defaultdict(int)
        for c in s1:
            need[c] += 1
        

        have = defaultdict(int)
        l = 0
        for r in range(len(s2)):
            have[s2[r]] += 1

            if r - l + 1 < len(s1):
                continue
            
            if r - l + 1 > len(s1):
                have[s2[l]] -= 1
                if have[s2[l]] == 0:
                    del have[s2[l]]
                l += 1

            if have == need:
                return True
            
        return False
