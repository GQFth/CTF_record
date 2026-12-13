import math
from Crypto.Util.number import long_to_bytes, bytes_to_long
from functools import reduce


def iroot(n, k):
	l, r = 1, 1 << ((n.bit_length() + k - 1) // k)
	while l <= r:
		mid = (l + r) // 2
		if mid ** k == n: return mid, True
		elif mid ** k < n: l = mid + 1
		else: r = mid - 1
	return r, False


def crt(c_list, n_list):
	N = reduce(lambda a, b: a * b, n_list)
	M = 0
	for c_i, n_i in zip(c_list, n_list):
		m_i = N // n_i
		M = (M + c_i * m_i * pow(m_i, -1, n_i)) % N
	return M


def fermat(n):
	a = math.isqrt(n) + 1
	while 1:
		b2 = a * a - n
		b = math.isqrt(b2)
		if b * b == b2: return a + b, a - b
		a += 1


def common_mod(n, e1, c1, e2, c2):
	a = pow(e1, -1, e2)
	b = (1 - a * e1) // e2
	return (pow(c1, a, n) * pow(c2, b, n)) % n










