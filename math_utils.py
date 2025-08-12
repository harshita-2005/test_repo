def add(a, b):
    """Return the sum of two numbers."""
    return a + b

def factorial(n):
    """Compute factorial recursively."""
    if n == 0:
        return 1
    elif n < 0:
        raise ValueError("Negative input not allowed")
    else:
        return n * factorial(n-1)

def is_prime(num):
    """Return True if num is prime, False otherwise."""
    if num <= 1:
        return False
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True
