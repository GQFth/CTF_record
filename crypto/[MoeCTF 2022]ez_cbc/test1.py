from Crypto.Util.number import *
import random

c = [748044282, 2053864743, 734492413, 675117672, 1691099828, 1729574447, 1691102180, 657669994, 1741780405, 842228028, 1909206003, 1797919307]
IV = bytes_to_long(b'cbc!')
m = [bytes_to_long(b'moec')]
k = IV ^ m[0] ^ c[0]
print(k)

for i in range(len(c) - 1):
    m.append(k ^ c[i] ^ c[i + 1])

for i in range(len(m)):
    print(long_to_bytes(m[i]).decode(), end = '')