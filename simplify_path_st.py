class Solution:
    def simplifyPath(self, path: str) -> str:
        simplified_path = ""

        if path[0] != "/":
            return simplified_path

        split_string = path.split("/")
        fields_stack = []

        for substring in split_string:
            if substring != "" and substring != ".":
                if substring == "..":
                    if fields_stack:
                        fields_stack.pop()
                else:
                    fields_stack.append(substring)

        while fields_stack:
            simplified_path = "/" + fields_stack.pop() + simplified_path

        if simplified_path == "":
            return "/"        
        
        return simplified_path

test_path = "/../"

solver = Solution()
result = solver.simplifyPath(test_path)
print("RESULT: \n\n", result)