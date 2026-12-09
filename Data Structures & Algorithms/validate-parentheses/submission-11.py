class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        stack = []

        for x in s:
            if x not in pairs:
                stack.append(x)
            else:
                if len(stack) > 0 and pairs[x] == stack[-1]:
                    stack.pop()
                else:
                    return False
        
        if len(stack) > 0:
            return False
        return True
