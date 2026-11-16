NUMS = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

def order(sentence:str):
    if sentence == "":
        return ""
    
    num_to_word_dict = {}
    words = sentence.split(" ")


    for word in words:
        for character in word:
            if character in NUMS:
                num_to_word_dict[int(character)] = word
                break

    sent_to_ret = num_to_word_dict[1]

    for i in range(2, 10):
        if i in num_to_word_dict:
            sent_to_ret += " " + num_to_word_dict[i]

    return sent_to_ret
