def ips_between(start: str, end: str):
    start_new = [int(num) for num in start.split(".")]
    end_new = [int(num) for num in end.split(".")]

    sum = 0

    for i in range(4):
        print(end_new[3 - i], start_new[3 - i])
        sum += (end_new[3 - i] - start_new[3 - i]) * 256**i

    return abs(sum)


print(ips_between("150.0.0.0", "150.0.0.1"))
