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


def generate_prime_numbers(number_of_primes) -> int:
    list_of_primes = [int]
    i = 0
    while len(list_of_primes) <= number_of_primes:
        if is_prime(i):
            list_of_primes.append(i)
        i = i + 1
        print(f"Count: {len(list_of_primes)}, last_prime: {list_of_primes[-1]}")


print(generate_prime_numbers(10_001))
