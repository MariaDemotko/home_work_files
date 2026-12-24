from math import gcd
from itertools import count, takewhile


def pythagorean_triples():
    for m in count(2):
        for n in range(1, m):
            if gcd(m, n) == 1 and (m - n) % 2:
                yield m*m - n*n, 2*m*n, m*m + n*n


# Способ 1: счётчик вручную
gen = pythagorean_triples()
for i in range(10):
    print(next(gen))
