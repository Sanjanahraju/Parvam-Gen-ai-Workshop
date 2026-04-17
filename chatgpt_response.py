# Function to check if a number is prime
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n/2) + 1):
        if n % i == 0:
            return False
    return True

# Function to print prime numbers in a given range
def print_primes(start, end):
    print("Prime numbers between", start, "and", end, "are:")
    for num in range(start, end + 1):
        if is_prime(num):
            print(num, end=" ")

# Main program
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

print_primes(start, end)