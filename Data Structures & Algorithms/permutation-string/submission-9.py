class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        alph_need = [0] * 26
        for x in s1:
            alph_need[ord(x) - ord('a')] += 1

        alph_have = [0] * 26
        l = 0
        for r in range(len(s2)):
            alph_have[ord(s2[r]) - ord('a')] += 1
            
            if r - l + 1 < len(s1):
                continue

            if r - l + 1 > len(s1):
                alph_have[ord(s2[l]) - ord('a')] -= 1
                l += 1

            if alph_need == alph_have:
                return True
        return False