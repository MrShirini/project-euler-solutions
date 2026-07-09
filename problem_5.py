def find_prime_numbers(n: int) -> list[int]:
    primes = []
    for number in range(2, n + 1):
        is_prime = True
        for i in range(2, int(number**0.5) + 1):
            if number % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(number)
    return primes


def highest_prime_orders(primes: list[int], maximum: int) -> int:
    results = []
    for prime in primes:
        result = prime
        while result <= maximum:
            if prime * result > maximum:
                break
            result *= prime
        results.append(result)
    return results


def multiply_prime_numbers(primes: list[int]) -> int:
    product = 1
    for prime in primes:
        product *= prime
    return product


primes = find_prime_numbers(20)
highest_order = highest_prime_orders(primes, 20)
product_of_primes = multiply_prime_numbers(highest_order)
print(product_of_primes)
