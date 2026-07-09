def multiples_of_3_and_5(upper_number):
    total_sum = 0
    for i in range(upper_number):
        if i % 3 == 0 or i % 5 == 0:
            total_sum += i
    return total_sum


print(multiples_of_3_and_5(1000))
