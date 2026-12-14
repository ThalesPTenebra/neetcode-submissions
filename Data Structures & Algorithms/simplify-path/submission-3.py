class Solution:
    def simplifyPath(self, path: str) -> str:
        splited = path.split("/")
        splited = filter(lambda x: x != "", splited )
        stack = []
        for x in splited:
            print(x)
            if x == ".." and stack:
                stack.pop()
                continue
            if x == ".." or x == ".":
                continue
            stack.append(x)
        print(stack)
        
        splited = "/" + "/".join(stack)

        return splited