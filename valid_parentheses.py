class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        for par in s:
            if (par == "(" or par == "[" or par == "{"):
                stack.append(par)
            else:
                match par:
                    case ")":
                        if (len(stack) > 0 and stack[-1] == "("):
                            stack.pop()
                        else:
                            return False
                    case "]":
                        if (len(stack) > 0 and stack[-1] == "["):
                            stack.pop()
                        else:
                            return False
                    case "}":
                        if (len(stack) > 0 and stack[-1] == "{"):
                            stack.pop()
                        else:
                            return False
                    case _:
                        return False
        return not stack


test = "()[]{}"

solver = Solution()
result = solver.isValid(test)
print("RESULT: \n\n", result)