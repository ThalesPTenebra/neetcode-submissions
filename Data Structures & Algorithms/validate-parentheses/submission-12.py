class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        pair = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        for x in s:
            if x in pair:
                if stack and stack[-1] == pair[x]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(x)

        if len(stack) == 0:
            return True
        else:
            return False