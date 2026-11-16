class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        op_stack = []

        for t in tokens:
            if t == "+":
                op2 = op_stack.pop()
                op1 = op_stack.pop()
                op_stack.append(op1 + op2)
            elif t == "-":
                op2 = op_stack.pop()
                op1 = op_stack.pop()
                op_stack.append(op1 - op2)
            elif t == "*":
                op2 = op_stack.pop()
                op1 = op_stack.pop()
                op_stack.append(op1 * op2)
            elif t == "/":
                op2 = op_stack.pop()
                op1 = op_stack.pop()
                op_stack.append(int(op1 / op2))
            else:
                op_stack.append(int(t))

        return op_stack.pop()
