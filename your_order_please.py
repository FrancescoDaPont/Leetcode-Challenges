def order(sentence:str):
    if sentence == "":
        return ""

    result = []
    
    words = sentence.split()

    for i in range(1, 10):
        for w in words:
            if str(i) in w:
                result.append(w)

    return " ".join(result) # Means: join all elems in result spacing them with " "