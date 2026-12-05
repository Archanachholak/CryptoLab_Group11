import secrets
import time
from sympy import isprime

def miller_rabin(n, bases):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1

    for a in bases:
        a %= n
        if a in (0, 1):
            continue

        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue

        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False

    return True

def generate_prime(bits=512, rounds=20):
    candidates = 0
    bases = [2 + i for i in range(rounds)]
    start = time.perf_counter()

    while True:
        candidates += 1
        candidate = secrets.randbits(bits)
        candidate |= (1 << (bits - 1)) | 1

        if miller_rabin(candidate, bases):
            elapsed = time.perf_counter() - start
            return candidate, candidates, elapsed, bases

prime, count, elapsed, bases = generate_prime()

print("GENERATED PRIME:", prime)
print("Actual bit length:", prime.bit_length())
print("Candidates tested:", count)
print("Miller-Rabin rounds:", len(bases))
print("Bases:", bases)
print("Execution time:", round(elapsed, 6), "seconds")
print("Miller-Rabin verification:", miller_rabin(prime, bases))
print("Independent SymPy verification:", isprime(prime))
