class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        need = defaultdict(int)
        for c in s1:
            need[c] += 1
        
        have = defaultdict(int)

        l = 0
        for r in range(len(s2)):
            if s2[r] in need:
                have[s2[r]] += 1
            
            if r - l + 1 > len(s1):
                if s2[l] in need:
                    have[s2[l]] -= 1
                l += 1
            
            print(need, have)
            if need == have:
                return True
        return False
            
