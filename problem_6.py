def sum_of_squires(n: int) -> int:
    result: int = 0
    for i in range(1, n + 1):
        result += i**2
    return result


def squire_of_sum(n: int) -> int:
    sum_ = 0
    for i in range(1, n + 1):
        sum_ += i
    result = sum_**2
    return result


answer = squire_of_sum(100) - sum_of_squires(100)
print(answer)
