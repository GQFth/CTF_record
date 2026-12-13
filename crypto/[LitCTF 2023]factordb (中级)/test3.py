from Crypto.Util.number import long_to_bytes
import math


e = 65537
n = 87924348264132406875276140514499937145050893665602592992418171647042491658461
c = 87677652386897749300638591365341016390128692783949277305987828177045932576708


def fermat(n):
	a = math.isqrt(n) + 1
	while 1:
		b2 = a * a - n
		b = math.isqrt(b2)
		if b * b == b2:
			return a + b, a - b
		a += 1


# p, q = fermat(n)
p = 275127860351348928173285174381581152299
q = 319576316814478949870590164193048041239
m = pow(c, pow(e, -1, (p - 1) * (q - 1)), n)
print(m.to_bytes((m.bit_length() + 7) // 8).decode())