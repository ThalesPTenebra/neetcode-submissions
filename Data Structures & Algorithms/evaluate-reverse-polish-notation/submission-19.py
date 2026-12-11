class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res = 0
        stack = []

        for x in tokens:
            if x == "+":
                c_sum = stack[-2] + stack[-1]
                res = c_sum
            elif x == "-":
                c_diff = stack[-2] - stack[-1]
                res = c_diff
            elif x == "*":
                c_mul = stack[-2] * stack[-1]
                res = c_mul
            elif x == "/":
                c_div = int(stack[-2] / stack[-1])
                res = c_div
            else:
                stack.append(int(x))
                continue
            stack.pop()
            stack.pop()
            stack.append(res)
            
        return  stack[-1]