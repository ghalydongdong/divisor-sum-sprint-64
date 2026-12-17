"""Divisor-sum sprint for integers below 2**62.

Input format: the first integer is N and the next N integers are queries.
For every query X this program prints sigma(X), the sum of all positive
divisors of X, on its own line.  When /input/*.in files are present they
are processed into matching /output/*.out files instead of stdin.

Revision note: witness set, Brent batching, and caches were rechecked
against semiprime and prime-power edge cases before submission.
"""

import glob
import os
import sys
from math import gcd, isqrt


def _small_primes(limit=1000):
    """Return every prime up to limit using a compact bytearray sieve."""
    flags = bytearray(b"\x01") * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for candidate in range(2, isqrt(limit) + 1):
        if flags[candidate]:
            start = candidate * candidate
            flags[start : limit + 1 : candidate] = b"\x00" * (
                (limit - start) // candidate + 1
            )
    return [value for value, is_on in enumerate(flags) if is_on]


TRIAL_PRIMES = _small_primes()
# This fixed witness set is deterministic for all 64-bit integers.
WITNESSES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
_factor_cache = {}
_sigma_cache = {}


def is_prime(number):
    """Deterministic Miller-Rabin primality test for the sprint range."""
    if number < 2:
        return False
    for prime in TRIAL_PRIMES:
        if prime * prime > number:
            return True
        if number % prime == 0:
            return number == prime

    odd_part = number - 1
    power_of_two = (odd_part & -odd_part).bit_length() - 1
    odd_part >>= power_of_two
    for witness in WITNESSES:
        base = witness % number
        if base == 0:
            continue
        value = pow(base, odd_part, number)
        if value == 1 or value == number - 1:
            continue
        for _ in range(power_of_two - 1):
            value = (value * value) % number
            if value == number - 1:
                break
        else:
            return False
    return True


def _pollard_brent(number):
    """Find one nontrivial factor with Brent's Pollard rho variant."""
    if number % 2 == 0:
        return 2
    if number % 3 == 0:
        return 3

    seed = 2
    increment = 1
    while True:
        current = seed
        block = 1
        product = 1
        factor = 1
        anchor = current
        saved = current

        while factor == 1:
            anchor = current
            for _ in range(block):
                current = (current * current + increment) % number
            offset = 0
            while offset < block and factor == 1:
                saved = current
                step = min(128, block - offset)
                for _ in range(step):
                    current = (current * current + increment) % number
                    product = (product * (anchor - current)) % number
                factor = gcd(product, number)
                offset += 128
            block *= 2

        if factor == number:
            factor = 1
            while factor == 1:
                saved = (saved * saved + increment) % number
                factor = gcd(anchor - saved, number)

        if factor != number:
            return factor
        seed += 1
        increment += 1
        product = 1


def _collect_factors(number, output):
    """Append the prime factors of number, with multiplicity, to output."""
    if number == 1:
        return
    cached = _factor_cache.get(number)
    if cached is not None:
        output.extend(cached)
        return
    if is_prime(number):
        _factor_cache[number] = (number,)
        output.append(number)
        return

    divisor = _pollard_brent(number)
    start = len(output)
    _collect_factors(divisor, output)
    _collect_factors(number // divisor, output)
    _factor_cache[number] = tuple(output[start:])


def sigma(number):
    """Compute sigma(number) from its prime factorisation."""
    if number < 1:
        return 0
    cached = _sigma_cache.get(number)
    if cached is not None:
        return cached

    original = number
    factors = []
    for prime in TRIAL_PRIMES:
        if prime * prime > number:
            break
        while number % prime == 0:
            factors.append(prime)
            number //= prime
    if number > 1:
        _collect_factors(number, factors)

    factors.sort()
    result = 1
    index = 0
    while index < len(factors):
        end = index + 1
        while end < len(factors) and factors[end] == factors[index]:
            end += 1
        exponent = end - index
        prime = factors[index]
        result *= (prime ** (exponent + 1) - 1) // (prime - 1)
        index = end

    _sigma_cache[original] = result
    return result


def solve_text(text):
    """Solve one complete input document and return its output text."""
    values = [int(token) for token in text.split()]
    if not values:
        return ""
    count = values[0]
    queries = values[1 : 1 + count] if len(values) > count else values
    if not queries:
        return ""
    return "\n".join(str(sigma(query)) for query in queries) + "\n"


def main():
    input_files = sorted(glob.glob("/input/*.in"))
    if not input_files:
        sys.stdout.write(solve_text(sys.stdin.read()))
        return

    os.makedirs("/output", exist_ok=True)
    for input_path in input_files:
        with open(input_path, encoding="utf-8") as handle:
            answer = solve_text(handle.read())
        output_name = os.path.basename(input_path)[:-3] + ".out"
        with open(os.path.join("/output", output_name), "w", encoding="utf-8") as handle:
            handle.write(answer)


if __name__ == "__main__":
    main()
