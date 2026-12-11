def diamond(n):
    result = ""
    if n == 0 or n < 0 or (n % 2 == 0):
        return None

    max_space: int = n // 2
    # Odd n case:
    for i in range(n):
        nr_spaces = abs(max_space - i)
        result += nr_spaces * " " + "*" * (n - 2 * nr_spaces) + "\n"

    return result
