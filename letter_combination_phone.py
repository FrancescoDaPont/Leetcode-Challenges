PHONE_KEYBOARD = {
    "2": ["a", "b", "c"],
    "3": ["d", "e", "f"],
    "4": ["g", "h", "i"],
    "5": ["j", "k", "l"],
    "6": ["m", "n", "o"],
    "7": ["p", "q", "r", "s"],
    "8": ["t", "u", "v"],
    "9": ["w", "x", "y", "z"]                   
}

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        list_to_return = []
        if not digits:
            return []
       
        def backtrack(ind: int, comb: str):
            if ind == len(digits):
                list_to_return.append(comb)
                return
            else:
                curr_letters = PHONE_KEYBOARD[digits[ind]]
                for letter in curr_letters:
                    backtrack(ind + 1, comb + letter)

        backtrack(0, "")
        
        return list_to_return


test = "234"

solver = Solution()
result = solver.letterCombinations(test)

print("RESULT: \n\n", result)