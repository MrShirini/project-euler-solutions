total_numbers_until = 152_000


def sum_of_odd_numbers(total_numbers_until):
    sum = 0
    for i in range(total_numbers_until):
        square_number = i**2
        if square_number % 2 == 1:
            sum += square_number
    return sum


print(sum_of_odd_numbers(total_numbers_until))
