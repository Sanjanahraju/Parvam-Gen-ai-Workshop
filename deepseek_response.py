import math

def is_prime(num):
    """Check if a number is prime."""
    if num <= 1:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True

def print_primes(limit):
    """Print all prime numbers up to the given limit."""
    primes = [num for num in range(2, limit + 1) if is_prime(num)]
    print(f"Prime numbers up to {limit}: {primes}")

# Example usage
n = int(input("Enter the upper limit to find primes: "))
print_primes(n)