class Solution:
    def decodeString(self, s: str) -> str:
        # 2[a3[b]]c
        str_stack = []
        n_stack = []
        n = 0
        curr = ""

        for c in s:
            if c.isdigit():
                n = n * 10 + int(c)
            elif c == "[":
                n_stack.append(n)
                str_stack.append(curr)
                n = 0
                curr = ""
            elif c == "]":
                curr *= n_stack.pop()
                curr = str_stack.pop() + curr
            else:
                curr += c
        return curr