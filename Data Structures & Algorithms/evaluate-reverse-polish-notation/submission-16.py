class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        # 
        for x in tokens:
            res = 0
            if x == "+":
                res = stack[-1] + stack[-2]
            elif x == "*":
                res = stack[-1] * stack[-2]
            elif x == "-":
                res = stack[-2] - stack[-1]
            elif x == "/":
                res = int(stack[-2] / stack[-1])
            else:
                stack.append(int(x))
                continue
            stack.pop()
            stack.pop()
            stack.append(res)
            

        return int(stack[-1])