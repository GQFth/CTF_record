import gmpy2
from math import isqrt

def ferma(n):
    a = isqrt(n)
    b2 = a * a - n

    while b2 < 0 or not gmpy2.is_square(b2):
        a += 1
        b2 = a * a - n
    
    b = isqrt(b2)
    p = a - b
    q = a + b
    return p, q

n = 87924348264132406875276140514499937145050893665602592992418171647042491658461
p, q = ferma(n)
print('p = {p}\n q = {q}')