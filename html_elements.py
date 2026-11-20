import re

"""/*
Coderbyte coding challenge: HTML Elements

Using the Python language, have the function HTMLElements(str) read the str
parameter being passed which will be a string of HTML DOM elements and plain
text. The elements that will be used are: b, i, em, div, p. For example: if str
is "<div><b><p>hello world</p></b></div>" then this string of DOM elements is
nested correctly so your program should return the string true. If a string is
not nested correctly, return the first element encountered where, if changed
into a different element, would result in a properly formatted string. If the
string is not formatted properly, then it will only be one element that needs to
be changed.

For example: if str is "<div><i>hello</i>world</b>" then your program should
return the string div because if the first <div> element were changed into a
<b>, the string would be properly formatted.

Sample test cases:

Input:  "<div><div><b></b></div></p>"
Output: "div"

Input:  "<div>abc</div><p><em><i>test test test</b></em></p>"
Output: "i"
*/"""

# First solution
"""HTML_DICT = {"b": "b", "i": "i", "e": "em", "d": "div", "p": "p"}


class Solution:
    def HTMLElements(self, input_string: str):
        stack_elems = []
        val_to_return = "true"

        for i in range(len(input_string)):
            curr_char = input_string[i]
            if curr_char == "<":
                if input_string[i + 1] != "/":
                    # Append open tags
                    open_tag = HTML_DICT[input_string[i + 1]]
                    stack_elems.append(open_tag)
                else:
                    close_tag = HTML_DICT[input_string[i + 2]]
                    if not stack_elems:
                        return "false"
                    curr_tag: str = stack_elems.pop()

                    if close_tag != curr_tag:
                        if val_to_return == "true":
                            val_to_return = curr_tag
                        else:
                            return "false"
        if stack_elems:
            val_to_return = "false"
        return val_to_return"""


# The solution given by gemini, more polished over reading the tags,
# I think it didn't get the fact that discrepancies b2n open and
# closed tags result in a "false", so I think my previous solution
# is equivalent to this one.
class Solution:
    def HTMLElements(self, input_string: str) -> str:
        tokens: list[str] = re.findall(r"<(/?[a-z]+)>", input_string)
        stack: list[str] = []
        first_mismatch: tuple[str, str] | None = None

        for token in tokens:
            if not token.startswith("/"):
                stack.append(token)
            else:
                close_tag = token[1:]
                if not stack:
                    return "false"
                open_tag = stack.pop()
                if open_tag != close_tag and first_mismatch is None:
                    first_mismatch = (open_tag, close_tag)

        if first_mismatch is not None:
            open_tag, _ = first_mismatch
            return open_tag

        if stack:
            return "false"

        return "true"


test_input = "<div><b>hello</b>"
solver = Solution()
result = solver.HTMLElements(test_input)

print("RESULT:\n\n", result)
