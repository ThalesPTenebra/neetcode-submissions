class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = 0
        stack = []

        for x in operations:
            print(x)
            if x == "+":
                stack.append(stack[-1] + stack[-2])
            elif x == "C":
                stack.pop()
            elif x == "D":
                stack.append(stack[-1] * 2)
            else:
                stack.append(int(x))
        return sum(stack)