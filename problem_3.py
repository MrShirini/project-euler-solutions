import math


def is_prime(number: int) -> bool:
    if number < 2:
        return False
    if number == 2:
        return True
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:
            return False
    return True


def largest_prime_factor(number: int) -> int:
    factor = 1
    largest_prime_factor_number = 1
    check_until = round(math.sqrt(number) + 1)

    for i in range(2, check_until):
        if number % i == 0:
            factor = i
            j = 2
            is_prime_ = True

            while j <= round(math.sqrt(factor) + 1):
                if factor % j == 0:
                    is_prime_ = False
                    break
                j += 1
            if is_prime_:
                other_factor = number // factor

                if is_prime(other_factor):
                    if (
                        other_factor > factor
                        and other_factor > largest_prime_factor_number
                    ):
                        largest_prime_factor_number = other_factor
                else:
                    if factor > largest_prime_factor_number:
                        largest_prime_factor_number = factor

    return largest_prime_factor_number


print(largest_prime_factor(600851475143))
