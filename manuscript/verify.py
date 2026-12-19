import argparse
from fractions import Fraction
import hashlib
import json
from math import factorial, gcd
from pathlib import Path


def prime_factors(value):
    factors = []
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            factors.append(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor += 1
    if value > 1:
        factors.append(value)
    return factors


def valuation(prime, value):
    assert value > 0
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def rational_coefficients(base, power, limit):
    coefficients = [Fraction(1)]
    for index in range(1, limit + 1):
        coefficients.append(sum(
            (coefficients[previous] / base ** ((index - previous) ** power)
             for previous in range(index)), Fraction(0)) / index)
    return coefficients


def cycle_coefficients(base, power, limit):
    scaled = [1]
    for index in range(1, limit + 1):
        scaled.append(sum(
            factorial(index - 1) // factorial(index - length)
            * base ** (index ** power - length ** power - (index - length) ** power)
            * scaled[index - length]
            for length in range(1, index + 1)))
    return [Fraction(scaled[index], factorial(index) * base ** (index ** power))
            for index in range(limit + 1)]


def expected_denominator(base, power, index):
    if index == 0:
        return 1
    denominator = base ** (index ** power)
    for prime in prime_factors(base):
        denominator *= prime ** valuation(prime, index)
    return denominator


def polynomial_coefficients(base, polynomial, limit):
    def exponent(index):
        return sum(coefficient * index ** degree
                   for degree, coefficient in enumerate(polynomial))

    rational = [Fraction(1)]
    scaled = [1]
    for index in range(1, limit + 1):
        rational.append(sum(
            (rational[index - length] / base ** exponent(length)
             for length in range(1, index + 1)), Fraction(0)) / index)
        scaled.append(sum(
            factorial(index - 1) // factorial(index - length)
            * base ** (exponent(index) - exponent(length) - exponent(index - length))
            * scaled[index - length]
            for length in range(1, index + 1)))
    integer_method = [Fraction(scaled[index], factorial(index) * base ** exponent(index))
                      for index in range(limit + 1)]
    assert rational == integer_method
    for index, coefficient in enumerate(rational):
        denominator = base ** exponent(index)
        if index:
            for prime in prime_factors(base):
                denominator *= prime ** valuation(prime, index)
        assert coefficient > 0
        assert coefficient.denominator == denominator
        assert gcd(coefficient.numerator, base) == 1
    canonical = ''.join(f'{index}:{value.numerator}/{value.denominator}\n'
                        for index, value in enumerate(rational)).encode()
    return {
        'base': base, 'polynomial_coefficients_ascending': polynomial,
        'indices': [0, limit], 'rational_and_integer_recurrences_equal': True,
        'exact_reduced_denominators_equal': True,
        'positive_numerators_coprime_to_base': True,
        'coefficient_sha256': hashlib.sha256(canonical).hexdigest(),
    }


def check_series(base, power, limit):
    coefficients = rational_coefficients(base, power, limit)
    assert coefficients == cycle_coefficients(base, power, limit)
    for index, coefficient in enumerate(coefficients):
        assert coefficient > 0
        assert coefficient.denominator == expected_denominator(base, power, index)
        if base == 2:
            assert coefficient.numerator % 2 == 1
    canonical = ''.join(f'{index}:{value.numerator}/{value.denominator}\n'
                        for index, value in enumerate(coefficients)).encode()
    return coefficients, {
        'base': base, 'power': power, 'indices': [0, limit],
        'rational_and_integer_recurrences_equal': True,
        'exact_reduced_denominators_equal': True,
        'positive_coefficients': True,
        'coefficient_sha256': hashlib.sha256(canonical).hexdigest(),
    }


def check_dyadic_identities(limit):
    sigma = [0] * (2 * limit + 1)
    for divisor in range(1, 2 * limit + 1):
        for multiple in range(divisor, 2 * limit + 1, divisor):
            sigma[multiple] += divisor
    product = 1
    reciprocal_sum = Fraction(0)
    for index in range(1, limit + 1):
        highest_power = 2 ** valuation(2, index)
        ratio = Fraction(sigma[2 * index], sigma[index])
        assert (1 / (ratio - 2) + 1) / 2 == highest_power
        product *= highest_power
        assert product == 2 ** (index - bin(index).count('1'))
        reciprocal_sum += Fraction(1, highest_power)
        assert reciprocal_sum == sum(
            (Fraction(index // 2 ** exponent - index // 2 ** (exponent + 1),
                      2 ** exponent) for exponent in range(index.bit_length())),
            Fraction(0))
    return {
        'indices': [1, limit], 'yanev_divisor_sum_identity_equal': True,
        'dyadic_products_equal': True, 'reciprocal_sum_formula_equal': True,
        'harmonic_mean_at_last_index': str(limit / reciprocal_sum),
        'limit_statements': 'The geometric and harmonic limits have written proofs in Corollary 6.',
    }


def check_table(path, coefficients, field, sequence):
    data = path.read_bytes()
    indices = []
    for line in data.decode().splitlines():
        content = line.split('#', 1)[0].strip()
        if not content:
            continue
        index_text, value_text = content.split()
        index = int(index_text)
        assert 0 <= index < len(coefficients)
        assert getattr(coefficients[index], field) == int(value_text)
        indices.append(index)
    assert indices and indices == list(range(min(indices), max(indices) + 1))
    return {
        'sequence': sequence, 'source_url': f'https://oeis.org/{sequence}/{path.name}',
        'source_sha256': hashlib.sha256(data).hexdigest(),
        'indices': [min(indices), max(indices)], 'terms_equal': len(indices),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--oeis-dir', type=Path)
    parser.add_argument('--output', type=Path, default=Path('checks.json'))
    args = parser.parse_args()
    cases = [(2, 2, 64), (2, 3, 20), (3, 2, 32), (6, 2, 24), (10, 3, 12)]
    results = []
    hanna = None
    for base, power, limit in cases:
        coefficients, result = check_series(base, power, limit)
        results.append(result)
        if (base, power) == (2, 2):
            hanna = coefficients
    tables = []
    if args.oeis_dir:
        for sequence, field in [('A174491', 'denominator'), ('A174490', 'numerator')]:
            name = 'b' + sequence[1:] + '.txt'
            tables.append(check_table(args.oeis_dir / name, hanna, field, sequence))
    polynomial_cases = [polynomial_coefficients(base, polynomial, limit)
                        for base, polynomial, limit in [
                            (2, [0, 1, 1], 24), (6, [0, 2, 3, 1], 12),
                            (3, [0, 2, 0, 1], 16), (4, [0, 0, 3], 20)]]
    for base, slope in [(2, 0), (2, 1), (6, 3)]:
        rational = [Fraction(1)]
        for index in range(1, 17):
            rational.append(sum(
                (rational[index - length] / base ** (slope * length)
                 for length in range(1, index + 1)), Fraction(0)) / index)
            assert rational[index] == Fraction(1, base ** (slope * index))
    report = {
        'schema_version': 1, 'arithmetic': 'exact integers and rational numbers',
        'scope': 'Finite coefficient comparisons; the note contains proofs for all stated indices.',
        'cases': results, 'oeis_tables': tables,
        'polynomial_cases': polynomial_cases,
        'linear_cases': {'base_and_slope': [[2, 0], [2, 1], [6, 3]],
                         'indices': [0, 16], 'geometric_coefficients_equal': True},
        'dyadic_identities': check_dyadic_identities(256),
        'initial_coefficients': [str(value) for value in hanna[:6]],
        'all_checks_passed': True,
    }
    args.output.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
