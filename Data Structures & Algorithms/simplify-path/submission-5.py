class Solution:
    def simplifyPath(self, path: str) -> str:
        # .. 
        splited = path.split("/")
        simp_path = []
        for x in splited:
            if x == "" or x == ".":
                continue
            elif x == "..":
                if simp_path:
                    simp_path.pop()
            else:
                simp_path.append(x)
        
        return "/" + "/".join(simp_path)