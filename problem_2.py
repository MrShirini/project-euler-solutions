def fibonacci_numbers(max_sum):
    total = 0
    fib_seq = [1, 2]
    next_value = 3
    while next_value <= max_sum:
        next_value = fib_seq[-1] + fib_seq[-2]
        if next_value <= max_sum:
            fib_seq.append(next_value)

    for i in fib_seq:
        if i % 2 == 0:
            total += i
    return total


print(fibonacci_numbers(4_000_000))
