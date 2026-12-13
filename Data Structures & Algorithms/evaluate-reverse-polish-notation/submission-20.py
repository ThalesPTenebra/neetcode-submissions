class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for x in tokens:
            if x == "+" or x == "-" or x == "/" or x == "*":
                last = stack.pop()
                before_last = stack.pop()
                if x == "+":
                    stack.append(last + before_last)
                elif x == "-":
                    stack.append(before_last - last)
                elif x == "*":
                    stack.append(before_last * last)
                elif x == "/":
                    stack.append(int(before_last / last))
            else:
                stack.append(int(x))
        return stack[-1]