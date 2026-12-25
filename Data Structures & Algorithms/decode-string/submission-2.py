class Solution:
    def decodeString(self, s: str) -> str:
        k = 0
        # k = 3
        # []
        # [] 
        # text = "b"
        # ] -> abbbabbbc

        k = 0
        text = ""
        text_stack = []
        num_stack = []

        for c in s:
            if c.isdigit():
                k = k * 10 + int(c)
            elif c == "[":
                text_stack.append(text)
                text = ""
                num_stack.append(k)
                k = 0
            elif c == "]":
                text = text_stack.pop() + text * num_stack.pop()
            else:
                text += c
        return text
        