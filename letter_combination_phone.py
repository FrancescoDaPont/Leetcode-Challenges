import copy

phone_keyboard = {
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
        current_list = []

        for num in digits:
            current_letters = phone_keyboard[num]

            if not list_to_return:
                for letter in current_letters:
                    list_to_return.append(letter)
                    current_list.append(letter)

            else:
                for curr_string in current_list:
                    prev_string = curr_string

                    for letter in current_letters:
                        list_to_return.append(prev_string + letter)
                    list_to_return.remove(curr_string)

                current_list = copy.deepcopy(list_to_return)

        return list_to_return

test = "234"

solver = Solution()
result = solver.letterCombinations(test)

print("RESULT: \n\n", result)