class Solution:
    def simplifyPath(self, path: str) -> str:
        splited = path.split("/")
        stack = []
        for el in splited:
            if el == "." or el == "":
                continue
            if el == "..":
                if stack:
                    stack.pop()
            else:
                stack.append(el)
        res = "/" + "/".join(stack)
        return res